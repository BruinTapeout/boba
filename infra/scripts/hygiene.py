#!/usr/bin/env python3
"""Keep simulation output and large binaries out of the repo.

Runs as part of the lint check and `make lint`. Blocks:
  * waveform dumps (.vcd, .fsdb, .fst, .vpd, .wlf, .trn/.dsn, .ghw, .lxt)
    and Cadence .shm waveform folders
  * simulator build and run folders (xcelium.d, INCA_libs, csrc, simv,
    simv.daidir, obj_dir, sim_build) and their logs and key files
  * any file over 5 MB

Results and waveforms belong on the server or in CI artifacts, not in Git.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_BYTES = 5 * 1024 * 1024
WAVE_SUFFIXES = {".vcd", ".fsdb", ".fst", ".vpd", ".wlf", ".trn", ".dsn", ".ghw", ".lxt", ".lxt2"}
SIM_DIRS = {"xcelium.d", "INCA_libs", "csrc", "simv.daidir", "obj_dir", "sim_build", ".simvision"}
SIM_FILES = {"simv", "xrun.log", "xrun.history", "xrun.key", "irun.log", "irun.key", "ucli.key", "vc_hdrs.h"}


def files():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
                         cwd=ROOT, capture_output=True, check=True).stdout.decode()
    return [f for f in out.split("\0") if f]


def problem(rel):
    p = Path(rel)
    parts = set(p.parts[:-1])
    if p.suffix.lower() in WAVE_SUFFIXES:
        return "waveform dump"
    if any(part.endswith(".shm") for part in p.parts[:-1]):
        return "Cadence waveform database (.shm)"
    if parts & SIM_DIRS:
        return f"simulator build folder ({', '.join(sorted(parts & SIM_DIRS))})"
    if p.name in SIM_FILES:
        return "simulator output file"
    full = ROOT / rel
    if full.is_file() and full.stat().st_size > MAX_BYTES:
        return f"file is {full.stat().st_size / 1e6:.1f} MB (limit 5 MB)"
    return None


def main():
    bad = [(f, why) for f in files() if (why := problem(f))]
    for f, why in bad:
        print(f"{f}: {why}; keep it out of the repo")
    if bad:
        print("\nRemove these from the commit (git rm --cached <file>). Waveforms and results stay on the server.")
        return 1
    print("hygiene: no waveforms, simulator output or large files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
