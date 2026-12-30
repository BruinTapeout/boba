#!/usr/bin/env python3
"""Run dvsim, and keep status.json up to date in each testbench folder while it runs.

setup.sh's dvsim() runs this in place of dvsim. Before a run starts, dvsim hands its whole job
list to a LogManager, which keeps the passed/failed/killed/running link folders in each
testbench folder, and then tells it every time a job's status changes. This subclasses it to
also write status.json at the start and on every change.

It reaches into dvsim's internals, so it only runs on the dvsim version setup.sh pins. On any
other version dvsim still runs, without status.json.
"""

import json
import os
import re
import sys
import time
from datetime import datetime
from importlib.metadata import version

import dvsim.scheduler.runner as runner
from dvsim.job.status import JobStatus
from dvsim.runtime.backend import LogResults
from dvsim.scheduler.log_manager import LogManager

DVSIM_VERSION = "1.60.0"
TEST_RE = re.compile(r"^(\d+)\.(.+)\.\d+$")  # a test's qual_name: <index>.<test>.<seed>
WAITING = (JobStatus.SCHEDULED, JobStatus.QUEUED)


class StatusLogManager(LogManager):
    def __init__(self, jobs):
        jobs = list(jobs)
        super().__init__(jobs)
        self._jobs = {j.id: j for j in jobs}
        self._status = {j.id: JobStatus.SCHEDULED for j in jobs}
        self._started = {}  # job id -> when it started running
        self._details = {}  # job id -> the failing line, or why it was killed
        self._tbs = {}  # testbench folder -> its job ids, in dvsim's order
        for j in jobs:
            self._tbs.setdefault(j.workspace_cfg.scratch_path, []).append(j.id)
        self._on = not any(j.dry_run for j in jobs)  # a dry run passes everything
        for tb in self._tbs if self._on else ():
            self._write(tb)

    def on_job_status_change(self, job, status):
        super().on_job_status_change(job, status)
        if not self._on:
            return
        try:
            old, self._status[job.id] = self._status[job.id], status
            if status == JobStatus.RUNNING:
                self._started[job.id] = time.monotonic()
            elif status == JobStatus.FAILED:
                self._details[job.id] = self._failure(job)
            elif status == JobStatus.KILLED:
                self._details[job.id] = {"reason": self._kill_reason(job, old)}
            self._write(job.workspace_cfg.scratch_path)
        except Exception as e:  # never let status.json break a run
            self._on = False
            print(f"status.json: stopped updating after an error: {e!r}", file=sys.stderr)

    def _failure(self, job):
        """The line dvsim failed the job on, using dvsim's own log check."""
        _, info = LogResults(job).get_status_from_logs()
        if info is None:
            return {"line": None, "error": "exited with an error; see the end of the log"}
        line = info.lines[0] if info.lines else None
        return {"line": line if isinstance(line, int) or line is None else line[0],
                "error": info.message}

    def _kill_reason(self, job, old):
        if old in WAITING:  # never started
            deps = [self._status.get(d) for d in job.dependencies]
            return "build failed" if JobStatus.FAILED in deps else "stopped"
        ran = time.monotonic() - self._started.get(job.id, time.monotonic())
        timeout = (job.timeout_mins or 0) * 60
        return "timeout" if timeout and ran >= timeout - 1 else "stopped"

    def _write(self, tb):
        def rel(path):
            return os.path.relpath(path, tb)

        status = {"queued": 0, "dispatched": 0, "running": 0,
                  "passed": 0, "failed": 0, "killed": 0}
        builds, passed, failed, killed = {}, [], [], []
        tests = 0
        for jid in self._tbs[tb]:
            job, st = self._jobs[jid], self._status[jid]
            name = "queued" if st in WAITING else st.name.lower()
            m = TEST_RE.match(job.qual_name) if job.job_type == "RunTest" else None
            if not m:  # a build, or a coverage job when running with --cov
                builds[job.qual_name] = {"status": name}
                if st == JobStatus.FAILED:
                    builds[job.qual_name].update(log=rel(job.log_path), **self._details[jid])
                continue
            tests += 1
            status[name] += 1
            status["dispatched"] += jid in self._started
            key = (m.group(2), int(m.group(1)))
            test = f"{m.group(1)}.{m.group(2)}"
            entry = {"test": test, "seed": (job.seed or 0) & 0xFFFFFFFF}
            if jid in self._started:
                entry["log"] = rel(job.log_path)
            if st == JobStatus.PASSED:
                passed.append((key, test))
            elif st == JobStatus.FAILED:
                failed.append((key, entry | self._details[jid]))
            elif st == JobStatus.KILLED:
                killed.append((key, entry | self._details[jid]))

        out = {
            "testbench": tb.name,
            "updated": datetime.now().astimezone().isoformat(timespec="seconds"),
            "summary": {"total": tests, **status},
            "builds": builds,
            "passed": [t for _, t in sorted(passed)],
            "failed": [e for _, e in sorted(failed, key=lambda x: x[0])],
            "killed": [e for _, e in sorted(killed, key=lambda x: x[0])],
        }
        tmp = tb / "status.json.tmp"
        tmp.write_text(json.dumps(out, indent=2) + "\n")
        tmp.replace(tb / "status.json")


def main():
    if version("dvsim") == DVSIM_VERSION:
        runner.LogManager = StatusLogManager
    else:
        print(f"status.json: not written; this was made for dvsim {DVSIM_VERSION}, "
              f"not {version('dvsim')}", file=sys.stderr)
    from dvsim.cli import main as dvsim_main

    sys.argv[0] = "dvsim"
    return dvsim_main()


if __name__ == "__main__":
    sys.exit(main())
