#!/usr/bin/env python3
"""Fail if anything that looks derived from the TSMC PDK is in the repo.

This repo is public. The PDK, and anything produced from it, stays on the UCLA
server under the NDA (see docs/nda.md). This check is a seatbelt, not a
guarantee: it blocks file types that only come out of the PDK flow, and text
that matches the patterns in infra/nda_patterns.txt.

Usage:
  python3 infra/scripts/nda_guard.py            # check every tracked file
  python3 infra/scripts/nda_guard.py FILE ...   # check only these files
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATTERNS = ROOT / "infra" / "nda_patterns.txt"

# File types that only come from the PDK or from running our design through it.
BLOCKED_SUFFIXES = {
    ".lib", ".db", ".lef", ".def", ".gds", ".gds2", ".gdsii", ".oas", ".oasis",
    ".sdf", ".spef", ".dspf", ".tf", ".itf", ".tluplus", ".tlup", ".captable", ".qrctech",
    ".cdl", ".scs", ".svrf", ".cal", ".rul", ".drc", ".lvs",
}
# Files allowed to mention the patterns (they describe the rule itself).
EXEMPT = {"infra/nda_patterns.txt", "infra/scripts/nda_guard.py", "docs/nda.md"}
MAX_TEXT_BYTES = 2_000_000


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
        files = [f for f in out.decode().split("\0") if f]
        if files:
            return files
    except (OSError, subprocess.CalledProcessError):
        pass
    skip = {".git", "site", "__pycache__", ".venv"}
    return [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and not skip.intersection(p.relative_to(ROOT).parts)]


def load_patterns():
    pats = []
    for n, line in enumerate(PATTERNS.read_text().splitlines(), 1):
        line = line.strip()
        if line and not line.startswith("#"):
            try:
                pats.append(re.compile(line, re.IGNORECASE))
            except re.error as e:
                sys.exit(f"infra/nda_patterns.txt:{n}: bad pattern: {e}")
    return pats


def main(argv):
    files = argv or tracked_files()
    pats = load_patterns()
    findings = []
    for rel in files:
        rel = Path(rel).as_posix()
        p = ROOT / rel
        if not p.is_file() or rel in EXEMPT:
            continue
        if p.suffix.lower() in BLOCKED_SUFFIXES:
            findings.append(f"{rel}: file type {p.suffix} is PDK output and can't live in this repo")
            continue
        if p.stat().st_size > MAX_TEXT_BYTES:
            continue
        try:
            text = p.read_text(errors="ignore")
        except OSError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for pat in pats:
                m = pat.search(line)
                if m:
                    findings.append(f"{rel}:{lineno}: matches NDA pattern '{pat.pattern}' ({m.group(0)!r})")
                    break
    if findings:
        print("NDA guard failed. Remove these, and tell the PD lead if PDK data was pushed:\n")
        print("\n".join(findings))
        print("\nSee docs/nda.md.")
        return 1
    print(f"NDA guard: {len(files)} file(s) checked, nothing found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
