#!/usr/bin/env python3
"""Lint boba's RTL: naming, filelists, then Verilator on each bundle.

Runs on every pull request, in the merge queue, and locally with `make lint`.

Conventions it enforces
  * One module, interface or package per .sv/.v file, named after the file
    (foo.sv holds module foo).
  * Every folder under rtl/ that holds RTL has a filelist named after the
    folder: rtl/memory/dcache/dcache.f. It lists the bundle's sources in
    compile order (packages first), with paths from the repo root. It may
    use +incdir+, +define+ and -f to pull in another filelist. Shared
    packages live in rtl/common/ with rtl/common/common.f, which every
    bundle gets automatically.
  * Every RTL file appears in some filelist, and every listed file exists.
  * The bundle's top module is named after its folder (module dcache).

Then each bundle is linted on its own with Verilator 5.020 --lint-only -Wall
(common.f + its filelist, top = folder name), warnings as errors. Off for
now: UNUSED* (stubs have unused inputs), MULTITOP, and DECLFILENAME (the
naming check covers it). Exceptions go in infra/lint/waivers.vlt, one narrow
line with a reason, approved by boba-infra.

The same filelists feed Xcelium on the server, so lint and simulation always
compile the same sources.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WAIVERS = ROOT / "infra" / "lint" / "waivers.vlt"
COMMON = Path("rtl/common/common.f")
SKIP_DIRS = {"rtl/include"}
OFF = ["MULTITOP", "DECLFILENAME", "UNUSEDSIGNAL", "UNUSEDPARAM", "UNUSEDGENVAR"]
DECL = re.compile(r"^\s*(?:(?:virtual|static|automatic)\s+)*(module|interface|package)\s+(?:automatic\s+|static\s+)?([A-Za-z_]\w*)", re.M)
DIAG = re.compile(r"^%(Error|Warning)(?:-([A-Z0-9_]+))?: ([^:\s]+):(\d+):(?:(\d+):)?\s*(.*)$")
IN_CI = os.environ.get("GITHUB_ACTIONS") == "true"
seen_msgs = set()


def report(path, line, msg):
    key = (path, str(line), msg)
    if key in seen_msgs:
        return 0
    seen_msgs.add(key)
    if IN_CI:
        print(f"::error file={path},line={line}::{msg}")
    print(f"{path}:{line}: {msg}")
    return 1


def rtl_files():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", "rtl"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    return sorted(f for f in out if (ROOT / f).is_file())


def strip_comments(text):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def decls(f):
    return DECL.findall(strip_comments((ROOT / f).read_text(errors="ignore")))


def parse_filelist(f, stack=()):
    """Return (sources, options, problems) for a filelist, following -f."""
    if f in stack:
        return [], [], [(f, 1, f"filelist includes itself through {' -> '.join(stack)}")]
    if not (ROOT / f).is_file():
        return [], [], [(stack[-1] if stack else f, 1, f"filelist {f} doesn't exist")]
    srcs, opts, probs = [], [], []
    toks = []
    for n, line in enumerate((ROOT / f).read_text().splitlines(), 1):
        line = re.sub(r"(//|#).*", "", line).strip()
        toks += [(n, t) for t in line.split()]
    i = 0
    while i < len(toks):
        n, t = toks[i]
        if t in ("-f", "-F") and i + 1 < len(toks):
            s, o, p = parse_filelist(toks[i + 1][1], stack + (f,))
            srcs += s; opts += o; probs += p
            i += 2
            continue
        if t.startswith(("+incdir+", "+define+")):
            opts.append(t)
        elif t.startswith(("-", "+")):
            pass  # simulator-only options; Verilator ignores them here
        elif not (ROOT / t).is_file():
            probs.append((f, n, f"listed file {t} doesn't exist"))
        else:
            srcs.append(t)
        i += 1
    return srcs, opts, probs


def main():
    all_files = rtl_files()
    sources = [f for f in all_files if f.endswith((".sv", ".v"))]
    if not sources:
        print("lint: no RTL under rtl/ yet, nothing to check")
        return 0
    errors = 0

    # 1. naming
    for f in sources:
        d = decls(f)
        if len(d) != 1:
            errors += report(f, 1, f"declares {len(d)} modules/interfaces/packages; put exactly one per file")
        elif d[0][1] != Path(f).stem:
            errors += report(f, 1, f"{d[0][0]} '{d[0][1]}' must live in a file named {d[0][1]}{Path(f).suffix}")

    # 2. filelists: one per folder with RTL, every file listed, every listed file real
    folders = sorted({str(Path(f).parent) for f in sources} - SKIP_DIRS)
    common_srcs, common_opts = [], []
    if (ROOT / COMMON).is_file():
        common_srcs, common_opts, probs = parse_filelist(str(COMMON))
        for p in probs:
            errors += report(*p)
    listed = set(common_srcs)
    bundles = []
    for d in folders:
        if d == str(COMMON.parent):
            continue
        fl = f"{d}/{Path(d).name}.f"
        if not (ROOT / fl).is_file():
            errors += report(d + "/" + next(Path(f).name for f in sources if str(Path(f).parent) == d), 1,
                             f"{d}/ has RTL but no filelist; add {fl} listing its sources in compile order")
            continue
        srcs, opts, probs = parse_filelist(fl)
        for p in probs:
            errors += report(*p)
        listed.update(srcs)
        bundles.append((d, fl, srcs, opts))
    covered = {b[0] for b in bundles} | {str(COMMON.parent)}
    for f in sources:
        if f not in listed and str(Path(f).parent) in covered:
            errors += report(f, 1, f"not listed in any filelist; add it to {Path(f).parent}/{Path(f).parent.name}.f")

    # 3. Verilator, one bundle at a time
    for d, fl, srcs, opts in bundles:
        top = Path(d).name
        files = list(dict.fromkeys(common_srcs + srcs))
        if not files:
            continue
        cmd = ["verilator", "--lint-only", "-Wall", "--timing", *[f"-Wno-{w}" for w in OFF]]
        cmd += ["+incdir+rtl/include"] if (ROOT / "rtl/include").is_dir() else []
        cmd += list(dict.fromkeys(common_opts + opts))
        if any(name == top and kind == "module" for f in srcs for kind, name in decls(f)):
            cmd += ["--top-module", top]
        if WAIVERS.exists():
            cmd.append(str(WAIVERS.relative_to(ROOT)))
        r = subprocess.run(cmd + files, cwd=ROOT, capture_output=True, text=True)
        out, found = r.stdout + r.stderr, 0
        for line in out.splitlines():
            m = DIAG.match(line)
            if m:
                sev, code, path, lineno, _, msg = m.groups()
                found += 1
                if msg.startswith(("This may be because", "...")):
                    continue
                errors += report(path, lineno, f"{code or sev}: {msg}")
        if r.returncode and not found:
            print(f"{fl}: Verilator failed\n{out.strip()}")
            errors += 1

    print(f"lint: {len(sources)} file(s) in {len(bundles)} bundle(s), {errors} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
