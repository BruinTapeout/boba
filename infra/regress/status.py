#!/usr/bin/env python3
"""Write status.json for each testbench folder from dvsim's passed/failed/killed/running folders.

    status.py scratch/main/counter-sim-xcelium     # one testbench folder
    status.py --since <unix time> scratch          # every testbench folder a run touched since then

setup.sh's dvsim() runs the second form after every run. dvsim keeps a link to each job's
run folder in <testbench>/{running,passed,failed,killed}/ and moves it as the job's state
changes, so those folders say which bucket each test is in. This script adds the failing
line from each failed test's log, and a reason for each killed test.
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

import hjson  # installed with dvsim

ROOT = Path(__file__).resolve().parents[2]
BUCKETS = ("running", "passed", "failed", "killed")
TEST_RE = re.compile(r"^(\d+)\.(.+)\.(\d+)$")  # <index>.<test>.<seed>; builds have no seed


def load_patterns():
    """Pass and fail patterns from the shared configs. dvsim joins lists from imported configs."""
    pats = {k: [] for k in ("build_pass", "build_fail", "run_pass", "run_fail")}
    for name in ("common_sim_cfg.hjson", "xcelium.hjson"):
        cfg = hjson.loads((ROOT / "dv/dvsim" / name).read_text())
        for k in pats:
            pats[k] += cfg.get(f"{k}_patterns", [])
    return pats


def first_failure(log, kind, pats):
    """The line dvsim failed the job on, found the way dvsim finds it: (line number, text)."""
    try:
        lines = log.read_text(errors="replace").splitlines()
    except OSError:
        return None, f"no log at {log.name}"
    fail = [re.compile(p) for p in pats[f"{kind}_fail"]]
    missing = {p for p in pats[f"{kind}_pass"]}
    for n, line in enumerate(lines, 1):
        if any(r.search(line) for r in fail):
            return n, line.strip()
        missing -= {p for p in missing if re.search(p, line)}
    if missing:
        return None, "no line matching " + ", ".join(sorted(missing))
    return None, "exited with an error; see the end of the log"


def kill_reasons(tb):
    """Why each killed job was killed, from dvsim's end-of-run report: {name: (reason, started)}."""
    reasons = {}
    for rep in (tb.parent / "reports").glob("*.json"):
        try:
            buckets = json.loads(rep.read_text())["failed_jobs"]["buckets"]
        except (OSError, ValueError, KeyError, TypeError):
            continue  # index.json and other reports have no buckets
        for msg, jobs in buckets.items():
            if "timed out" in msg:
                why = ("timeout", True)
            elif "dependencies failed" in msg:
                why = ("build failed", False)
            elif "whilst waiting" in msg or "dependencies was killed" in msg:
                why = ("stopped", False)
            elif "SIG" in msg or "killed!" in msg:
                why = ("stopped", True)
            else:
                continue  # a failure, not a kill
            for job in jobs:
                if Path(job.get("log_path") or "").is_relative_to(tb):
                    reasons[job["qual_name"]] = why
    return reasons


def status(tb, pats):
    links = {b: sorted(p for p in (tb / b).iterdir() if p.is_symlink()) for b in BUCKETS}
    reasons = kill_reasons(tb)
    builds, tests = {}, {b: [] for b in BUCKETS}
    killed_after_start = 0
    for bucket, paths in links.items():
        for link in paths:
            odir = link.resolve()
            m = TEST_RE.match(link.name)
            if not m:  # a build, such as "default"
                b = {"status": bucket}
                if bucket == "failed":
                    line, text = first_failure(odir / "build.log", "build", pats)
                    b.update(log=os.path.relpath(odir / "build.log", tb), line=line, error=text)
                builds[link.name] = b
                continue
            index, test, seed = m.groups()
            name = f"{index}.{test}"
            if bucket in ("running", "passed"):
                tests[bucket].append((test, int(index), name))
                continue
            entry = {"test": name, "seed": int(seed) & 0xFFFFFFFF}
            log = odir / "run.log"
            if bucket == "failed":
                entry.update(log=os.path.relpath(log, tb))
                entry["line"], entry["error"] = first_failure(log, "run", pats)
            else:  # builds come before killed in BUCKETS, so a failed build is known by now
                fallback = ("build failed", False) if any(
                    b["status"] == "failed" for b in builds.values()) else ("unknown", None)
                reason, started = reasons.get(link.name, fallback)
                if started is None:
                    started = log.exists()
                if started:  # a test that never started may have an old log from an earlier run
                    entry["log"] = os.path.relpath(log, tb)
                    killed_after_start += 1
                entry["reason"] = reason
            tests[bucket].append((test, int(index), entry))

    for b in tests:
        tests[b] = [x[2] for x in sorted(tests[b], key=lambda x: (x[0], x[1]))]
    return {
        "testbench": tb.name,
        "updated": datetime.now().astimezone().isoformat(timespec="seconds"),
        "summary": {
            "dispatched": len(tests["running"]) + len(tests["passed"])
                          + len(tests["failed"]) + killed_after_start,
            "running": len(tests["running"]),
            "passed": len(tests["passed"]),
            "failed": len(tests["failed"]),
            "killed": len(tests["killed"]),
        },
        "builds": builds,
        "passed": tests["passed"],
        "failed": tests["failed"],
        "killed": tests["killed"],
    }


def testbenches(path, since):
    """Testbench folders under path: ones with dvsim's bucket folders, touched since `since`."""
    path = Path(path).resolve()
    found = [path] if all((path / b).is_dir() for b in BUCKETS) else [
        p.parent for p in path.rglob("passed")
        if p.is_dir() and all((p.parent / b).is_dir() for b in BUCKETS)]
    return [tb for tb in found if since is None or (tb / "passed").stat().st_mtime >= since]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+", help="testbench folders, or folders to search")
    ap.add_argument("--since", type=float, help="only folders a run touched after this unix time")
    args = ap.parse_args()
    pats = load_patterns()
    for path in args.paths:
        for tb in testbenches(path, args.since):
            out = tb / "status.json"
            tmp = out.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(status(tb, pats), indent=2) + "\n")
            tmp.replace(out)
            shown = out.relative_to(Path.cwd()) if out.is_relative_to(Path.cwd()) else out
            print(f"status: {shown}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
