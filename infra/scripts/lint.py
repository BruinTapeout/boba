#!/usr/bin/env python3
"""Lint boba's RTL: file naming plus a Verilator lint of everything under rtl/.

Runs on every pull request, in the merge queue, and locally with `make lint`.

Checks
  1. Naming: each .sv/.v file under rtl/ declares exactly one module,
     interface or package, named after the file (foo.sv -> module foo).
  2. Verilator --lint-only -Wall over all RTL together. Warnings are errors.
     Two warning groups are off for now because stubs trip them constantly:
     UNUSED* (unused inputs and parameters) and MULTITOP (several tops while
     the chip top doesn't exist yet). DECLFILENAME is off because check 1
     covers it with a clearer message.

Exceptions go in infra/lint/waivers.vlt, one line per waiver, reviewed by
boba-infra. Keep them narrow: one rule, one file, a few lines.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WAIVERS = ROOT / "infra" / "lint" / "waivers.vlt"
INCLUDE_DIRS = ["rtl/include"]
OFF = ["MULTITOP", "DECLFILENAME", "UNUSEDSIGNAL", "UNUSEDPARAM", "UNUSEDGENVAR"]
DECL = re.compile(r"^\s*(?:(?:virtual|static|automatic)\s+)*(module|interface|package)\s+(?:automatic\s+|static\s+)?([A-Za-z_]\w*)", re.M)
DIAG = re.compile(r"^%(Error|Warning)(?:-([A-Z0-9_]+))?: ([^:\s]+):(\d+):(?:(\d+):)?\s*(.*)$")
IN_CI = os.environ.get("GITHUB_ACTIONS") == "true"


def rtl_files():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", "rtl"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    return sorted(f for f in out if f.endswith((".sv", ".v")) and (ROOT / f).is_file())


def strip_comments(text):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def report(kind, path, line, msg):
    if IN_CI:
        print(f"::{kind} file={path},line={line}::{msg}")
    print(f"{path}:{line}: {msg}")


def naming(files):
    bad, packages, interfaces = 0, [], []
    for f in files:
        decls = DECL.findall(strip_comments((ROOT / f).read_text(errors="ignore")))
        stem = Path(f).stem
        if len(decls) != 1:
            report("error", f, 1, f"declares {len(decls)} modules/interfaces/packages; put exactly one per file")
            bad += 1
            continue
        kind, name = decls[0]
        if name != stem:
            report("error", f, 1, f"{kind} '{name}' must live in a file named {name}{Path(f).suffix}")
            bad += 1
        if kind == "package":
            packages.append(f)
        elif kind == "interface":
            interfaces.append(f)
    return bad, packages, interfaces


def verilator(files, packages, interfaces):
    ordered = packages + interfaces + [f for f in files if f not in packages and f not in interfaces]
    cmd = ["verilator", "--lint-only", "-Wall", "--timing"]
    cmd += [f"-Wno-{w}" for w in OFF]
    cmd += [f"+incdir+{d}" for d in INCLUDE_DIRS if (ROOT / d).is_dir()]
    if WAIVERS.exists():
        cmd.append(str(WAIVERS.relative_to(ROOT)))
    cmd += ordered
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    errors = 0
    for line in (r.stdout + r.stderr).splitlines():
        m = DIAG.match(line)
        if m:
            sev, code, path, lineno, _, msg = m.groups()
            report("error", path, lineno, f"{code or sev}: {msg}")
            errors += 1
        elif line.strip() and not line.startswith(("%Error: Exiting", " ", "\t")):
            print(line)
    if r.returncode and not errors:
        print((r.stdout + r.stderr).strip())
        errors = 1
    return errors


def main():
    files = rtl_files()
    if not files:
        print("lint: no RTL under rtl/ yet, nothing to check")
        return 0
    bad, packages, interfaces = naming(files)
    errors = verilator(files, packages, interfaces)
    total = bad + errors
    print(f"lint: {len(files)} file(s), {bad} naming problem(s), {errors} Verilator diagnostic(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
