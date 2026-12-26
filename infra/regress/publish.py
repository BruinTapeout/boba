#!/usr/bin/env python3
"""Publish one regression run to the boba-results repo, which feeds the Regressions page.

Runs on the UCLA server after a nightly run. It never sees logs: the runner hands it one
summary file in the format described in infra/regress/README.md.

  python3 infra/regress/publish.py RUN.json --results CLONE [--push]
      Check RUN.json, clean it, and write it into the boba-results clone at CLONE:
      runs/<id>.json, latest.json and history.json. With --push, commit and push.

  python3 infra/regress/publish.py --check FILE...
      Only check files: run files, or a history.json. CI uses this on the sample data.

Before anything is written, every text field is scrubbed of absolute paths, host names
and license-server addresses, and the whole file is checked against the NDA patterns.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORMAT = 1
KEEP = 120  # runs kept in history.json; the full archive stays in runs/
STATUSES = {"pass", "fail", "timeout", "error"}
SLUG = re.compile(r"^[a-z0-9_]+$")
RUN_ID = re.compile(r"^\d{4}-\d{2}-\d{2}(\.\d+)?$")
TEST = re.compile(r"^[A-Za-z0-9_.:\-]{1,120}$")
COMMIT = re.compile(r"^[0-9a-f]{7,40}$")
TIME = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)$")
SCRUB = [
    (re.compile(r"\b\d{2,5}@[\w.\-]+"), "<license>"),           # port@host license servers
    (re.compile(r"\b[\w\-]+(\.[\w\-]+)*\.(edu|com|net|org|local|internal)\b"), "<host>"),
    (re.compile(r"(?<![\w.])/(?:[\w.\-]+/)+[\w.\-]*"), "<path>"),  # absolute Unix paths
    (re.compile(r"\b[A-Za-z]:\\[^\s]*"), "<path>"),                # Windows paths
]


class Bad(Exception):
    pass


def nda_patterns():
    p = ROOT / "infra" / "nda_patterns.txt"
    lines = [l.strip() for l in p.read_text().splitlines()] if p.exists() else []
    return [re.compile(l, re.I) for l in lines if l and not l.startswith("#")]


def scrub(text):
    for pat, repl in SCRUB:
        text = pat.sub(repl, text)
    return text


def need(cond, msg):
    if not cond:
        raise Bad(msg)


def pct(v, where):
    need(isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 100, f"{where}: a percentage from 0 to 100")
    return round(float(v), 2)


def check_run(d):
    """Validate a run file and return a cleaned copy. Unknown keys are refused, not dropped,
    so nothing the runner adds by mistake (a log line, a path) slips through."""
    need(isinstance(d, dict), "run file: a JSON object")
    need(set(d) <= {"format", "run", "bundles"}, f"run file: unexpected keys {sorted(set(d) - {'format', 'run', 'bundles'})}")
    need(d.get("format") == FORMAT, f"format: must be {FORMAT}")
    r = d.get("run")
    need(isinstance(r, dict), "run: an object")
    need(set(r) <= {"id", "kind", "finished", "commit"}, f"run: unexpected keys {sorted(set(r) - {'id', 'kind', 'finished', 'commit'})}")
    need(isinstance(r.get("id"), str) and RUN_ID.match(r["id"]), "run.id: YYYY-MM-DD, or YYYY-MM-DD.N for a second run that day")
    need(r.get("kind") in {"nightly", "manual", "sample"}, "run.kind: nightly, manual or sample")
    need(isinstance(r.get("finished"), str) and TIME.match(r["finished"]), "run.finished: ISO time with an offset, like 2027-01-26T03:12:00-08:00")
    need(isinstance(r.get("commit"), str) and COMMIT.match(r["commit"]), "run.commit: the boba commit hash that was tested")
    b = d.get("bundles")
    need(isinstance(b, dict) and b, "bundles: an object with at least one bundle")
    out = {"format": FORMAT, "run": {k: r[k] for k in ("id", "kind", "finished", "commit")}, "bundles": {}}
    for slug, v in b.items():
        need(SLUG.match(slug), f"bundles: '{slug}' is not a bundle slug")
        need(isinstance(v, dict) and set(v) <= {"tests", "coverage"}, f"bundles.{slug}: only tests and coverage")
        tests = v.get("tests", [])
        need(isinstance(tests, list), f"bundles.{slug}.tests: a list")
        clean = []
        for i, t in enumerate(tests):
            w = f"bundles.{slug}.tests[{i}]"
            need(isinstance(t, dict) and set(t) <= {"name", "seed", "status", "seconds", "signature"}, f"{w}: unexpected keys")
            need(isinstance(t.get("name"), str) and TEST.match(t["name"]), f"{w}.name: letters, digits and _ . : - only")
            need(isinstance(t.get("seed"), int) and not isinstance(t["seed"], bool) and t["seed"] >= 0, f"{w}.seed: a non-negative integer")
            need(t.get("status") in STATUSES, f"{w}.status: one of {sorted(STATUSES)}")
            c = {"name": t["name"], "seed": t["seed"], "status": t["status"]}
            if "seconds" in t:
                need(isinstance(t["seconds"], (int, float)) and not isinstance(t["seconds"], bool) and t["seconds"] >= 0, f"{w}.seconds: a non-negative number")
                c["seconds"] = round(float(t["seconds"]), 1)
            if t.get("signature"):
                need(isinstance(t["signature"], str), f"{w}.signature: text")
                c["signature"] = scrub(" ".join(t["signature"].split()))[:200]
            clean.append(c)
        cov = v.get("coverage", {})
        need(isinstance(cov, dict) and set(cov) <= {"code", "functional"}, f"bundles.{slug}.coverage: only code and functional")
        entry = {"tests": clean}
        if cov:
            entry["coverage"] = {k: pct(x, f"bundles.{slug}.coverage.{k}") for k, x in cov.items()}
        out["bundles"][slug] = entry
    text = json.dumps(out)
    for pat in nda_patterns():
        need(not pat.search(text), f"matches an NDA pattern ({pat.pattern}); nothing was written")
    return out


def summary(run):
    """One run's entry in history.json: counts and coverage per bundle."""
    bundles = {}
    for slug, v in run["bundles"].items():
        s = {"total": len(v["tests"]), "passed": sum(t["status"] == "pass" for t in v["tests"])}
        s.update(v.get("coverage", {}))
        bundles[slug] = s
    r = run["run"]
    return {"id": r["id"], "kind": r["kind"], "finished": r["finished"], "commit": r["commit"], "bundles": bundles}


def check_history(d):
    need(isinstance(d, dict) and d.get("format") == FORMAT and isinstance(d.get("runs"), list), "history: {format, runs}")
    for i, r in enumerate(d["runs"]):
        need(isinstance(r, dict) and RUN_ID.match(str(r.get("id"))) and isinstance(r.get("bundles"), dict), f"history.runs[{i}]: id and bundles")
        for slug, s in r["bundles"].items():
            need(SLUG.match(slug) and isinstance(s.get("total"), int) and isinstance(s.get("passed"), int) and 0 <= s["passed"] <= s["total"],
                 f"history.runs[{i}].bundles.{slug}: total and passed counts")
            for k in ("code", "functional"):
                if k in s:
                    pct(s[k], f"history.runs[{i}].bundles.{slug}.{k}")
    ids = [r["id"] for r in d["runs"]]
    need(ids == sorted(ids), "history: runs must be oldest first")
    return d


def known_slugs():
    try:
        import yaml
        return {b["slug"] for b in yaml.safe_load((ROOT / "infra" / "bundles.yaml").read_text())["bundles"]}
    except Exception:
        return None


def publish(run_file, results, push):
    run = check_run(json.loads(Path(run_file).read_text()))
    slugs = known_slugs()
    if slugs:
        for s in sorted(set(run["bundles"]) - slugs):
            print(f"warning: '{s}' is not a bundle in infra/bundles.yaml; the page lists it under Other", file=sys.stderr)
    results = Path(results)
    need((results / ".git").exists(), f"{results} is not a clone of boba-results")
    rid = run["run"]["id"]
    (results / "runs").mkdir(exist_ok=True)
    (results / "runs" / f"{rid}.json").write_text(json.dumps(run, indent=1) + "\n")
    hist_path = results / "history.json"
    hist = json.loads(hist_path.read_text()) if hist_path.exists() else {"format": FORMAT, "runs": []}
    runs = [r for r in hist["runs"] if r["id"] != rid] + [summary(run)]
    runs.sort(key=lambda r: r["id"])
    hist = {"format": FORMAT, "runs": runs[-KEEP:]}
    hist_path.write_text(json.dumps(hist, indent=1) + "\n")
    if runs[-1]["id"] == rid:
        (results / "latest.json").write_text(json.dumps(run, indent=1) + "\n")
    s = summary(run)["bundles"].values()
    line = f"{run['run']['kind']} {rid}: {sum(x['passed'] for x in s)}/{sum(x['total'] for x in s)} passing"
    print(line)
    if push:
        git = ["git", "-C", str(results)]
        subprocess.run(git + ["add", "runs", "history.json", "latest.json"], check=True)
        if subprocess.run(git + ["diff", "--cached", "--quiet"]).returncode:
            subprocess.run(git + ["commit", "-q", "-m", line], check=True)
            subprocess.run(git + ["push", "-q"], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--results", help="path to a clone of boba-results")
    ap.add_argument("--push", action="store_true", help="commit and push the result")
    ap.add_argument("--check", action="store_true", help="only check the files")
    a = ap.parse_args()
    try:
        if a.check:
            for f in a.files:
                d = json.loads(Path(f).read_text())
                (check_history if isinstance(d, dict) and "runs" in d else check_run)(d)
                print(f"ok  {f}")
            return 0
        need(len(a.files) == 1 and a.results, "publish takes one run file and --results")
        publish(a.files[0], a.results, a.push)
        return 0
    except (Bad, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
