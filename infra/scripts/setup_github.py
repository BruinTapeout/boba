#!/usr/bin/env python3
"""Create boba's labels, milestones and tracking issues on GitHub with the gh CLI.

Runs as whoever is logged in to gh, so it needs write access to the repo.
Safe to re-run: labels are updated in place, and milestones and issues that
already exist (same title) are skipped.

  gh auth login                                  # once
  python3 infra/scripts/setup_github.py --dry-run        # print what it would do
  python3 infra/scripts/setup_github.py                  # labels, milestones, bundle and decision issues
  gh auth refresh -s project                     # once, before --project
  python3 infra/scripts/setup_github.py --project        # also create the Project board and add the issues
"""
import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DATA = yaml.safe_load((ROOT / "infra" / "bundles.yaml").read_text())
LABELS = yaml.safe_load((ROOT / ".github" / "labels.yml").read_text())
ORG, REPO = DATA["github"]["org"], DATA["github"]["repo"]
FULL = f"{ORG}/{REPO}"
DOCS = f"https://{ORG.lower()}.github.io/{REPO}"
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
GMAP = {g["key"]: g for g in DATA["groups"]}
DRY = False


def fmt(d):
    y, m, dd = (int(x) for x in str(d).split("-"))
    return f"{MON[m - 1]} {dd}"


def gh(*args, capture=False):
    cmd = ["gh", *args]
    if DRY and not capture:
        print("  $", " ".join(shlex.quote(a) for a in cmd))
        return ""
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"gh failed: {' '.join(cmd)}\n{r.stderr.strip()}")
    return r.stdout


def existing_issue_titles():
    if DRY:
        return set()
    out = gh("issue", "list", "-R", FULL, "--state", "all", "--limit", "1000", "--json", "title", capture=True)
    return {i["title"] for i in json.loads(out or "[]")}


def labels():
    print("Labels")
    for lab in LABELS:
        gh("label", "create", lab["name"], "-R", FULL, "--color", lab["color"],
           "--description", lab.get("description", ""), "--force")


def milestones():
    print("Milestones")
    have = set()
    if not DRY:
        out = gh("api", f"repos/{FULL}/milestones?state=all&per_page=100", capture=True)
        have = {m["title"] for m in json.loads(out or "[]")}
    for m in DATA["milestones"]:
        title = f"{m['id']} {m['name']}"
        if title in have:
            continue
        gh("api", f"repos/{FULL}/milestones", "-f", f"title={title}",
           "-f", f"due_on={m['date']}T23:59:59Z", "-f", f"description={m['means']}")


def bundle_body(b):
    g = GMAP[b["group"]]
    spec = f"{DOCS}/spec/{g['folder']}/{b['slug']}/"
    lines = [f"**{b['id']} {b['name']}**: spec page {spec}", "",
             f"- Owner: {b.get('owner') or 'unassigned'}",
             f"- DV owner: {b.get('dv') or ''}",
             f"- RTL folder: `{b['folder']}/`", ""]
    if b["group"] == "opt":
        lines += [f"Optional bundle: earliest start {fmt(b['start'])}, feature complete {fmt(b['due'])}, "
                  "on the chip only if it passes the Apr 23 gate behind an enable bit that defaults off.", ""]
    lines += ["### Stages", ""]
    if b.get("stub"):
        lines.append(f"- [ ] Stub merged into the skeleton, smoke test green ({fmt(b['stub']['due'])}): {b['stub']['what']}")
    lines += [f"- [ ] Spec page filled in: microarchitecture, ports, timing",
              f"- [ ] Stage 1 RTL merged, testplan's directed tests passing in the nightly ({fmt(b['due'])})",
              "- [ ] DV owner signs off for the Apr 23 gate", "",
              "Post a one-line status here every Sunday: done, next, blocked."]
    return "\n".join(lines)


def decision_body(x):
    return "\n".join([
        f"**{x['id']}**: {x['question']}", "",
        f"- Needed by: {fmt(x['needed_by'])}",
        f"- Blocks: {x['blocks']}", "",
        f"Options, a recommendation and the final answer go in this thread. When decided, record it in "
        f"docs/decisions.md ({DOCS}/decisions/) and close this issue."])


def issues():
    print("Issues")
    have = existing_issue_titles()
    made = []
    for b in DATA["bundles"]:
        title = f"{b['id']} {b['name']}"
        if title in have:
            continue
        g = GMAP[b["group"]]
        gh("issue", "create", "-R", FULL, "--title", title, "--body", bundle_body(b),
           "--label", "bundle", "--label", f"group:{g['folder']}")
        made.append(title)
    for x in DATA["decisions"]:
        title = f"{x['id']} {x['question']}"
        if title in have:
            continue
        gh("issue", "create", "-R", FULL, "--title", title, "--body", decision_body(x), "--label", "decision")
        made.append(title)
    print(f"  {len(made)} issue(s) {'would be ' if DRY else ''}created")


def project():
    print("Project board")
    if DRY:
        gh("project", "create", "--owner", ORG, "--title", "boba")
        print("  then: fields Group, Health, DV owner; and every open bundle/decision issue added")
        return
    out = gh("project", "create", "--owner", ORG, "--title", "boba", "--format", "json", capture=True)
    num = str(json.loads(out)["number"])
    groups = ",".join(g["name"] for g in DATA["groups"])
    gh("project", "field-create", num, "--owner", ORG, "--name", "Group", "--data-type", "SINGLE_SELECT",
       "--single-select-options", groups, capture=True)
    gh("project", "field-create", num, "--owner", ORG, "--name", "Health", "--data-type", "SINGLE_SELECT",
       "--single-select-options", "On track,At risk,Blocked", capture=True)
    gh("project", "field-create", num, "--owner", ORG, "--name", "DV owner", "--data-type", "TEXT", capture=True)
    out = gh("issue", "list", "-R", FULL, "--state", "open", "--limit", "1000", "--json", "url,labels", capture=True)
    for i in json.loads(out or "[]"):
        names = {l["name"] for l in i["labels"]}
        if names & {"bundle", "decision"}:
            gh("project", "item-add", num, "--owner", ORG, "--url", i["url"], capture=True)
    print(f"  project #{num} created at https://github.com/orgs/{ORG}/projects/{num}")


def main():
    global DRY
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print the gh commands instead of running them")
    ap.add_argument("--project", action="store_true", help="also create the Project board (needs the project scope)")
    a = ap.parse_args()
    DRY = a.dry_run
    labels()
    milestones()
    issues()
    if a.project:
        project()


if __name__ == "__main__":
    main()
