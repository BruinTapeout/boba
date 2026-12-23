# Performance Counters & Trace Buffer

<div class="bundle-meta">
<div><span>Group</span><b>Execute & CSRs</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/execute/perf_trace/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

First the counters: cycle, retired-instruction and event counters (the agreed events, such as mispredicts, cache misses and stalls) wired from every group and readable as CSRs, so silicon results can be measured. Then the trace buffer: the last few hundred retired instructions from the commit log, held in a small buffer on the bus so the JTAG bus master can read it after a hang, with a freeze trigger on a PC match, a trap or [AGU](../../spec/memory/agu_mmio.md)'s stalled-ROB watchdog. Its depth is set by PD's area budget.

## Stub

Due Jan 25: cycle and retired-instruction counters.

## Later Stages

More events as Stage 2 features land, such as the memory dependence predictor's accuracy; PC sampling every N events for profiling on silicon.

## Depends On

Event signals from every group; CSR access through [CSRs](../../spec/execute/csr_trap.md); the agreed event list; commit log from [dispatch](../../spec/core-backend/dispatch.md); a bus slave port; the watchdog from [AGU](../../spec/memory/agu_mmio.md); JTAG reads through [JTAG](../../spec/platform/jtag.md); area from PD.

<!-- Everything below is written by the bundle owner and reviewed by the group lead. -->

## Microarchitecture

_To be written by the owner: the structure, its state, and how it handles stalls, flushes and reset._

## Ports

| Port | Width | Direction | Meaning |
|---|---|---|---|
| | | | |

## Parameters

| Parameter | Default | Meaning |
|---|---|---|
| | | |

## Timing and Latency

_To be written by the owner: cycles per operation, what is registered, the expected critical path._

## Verification

_To be written by the DV owner: the testplan, and what the stub's smoke test checks._

## Open Questions

- 
