# CSRs, Traps & Interrupt Tables

<div class="bundle-meta">
<div><span>Group</span><b>Execute & CSRs</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/execute/csr_trap/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

CSR file, trap and interrupt tables, trap-cause reporting to retire, and interrupt inputs from the peripherals.

## Stub

Due Jan 25: reads and writes for a handful of CSRs.

## Later Stages

Debug CSRs for a Stage 2 debug module.

## Depends On

Trap reporting to retire; interrupt lines; interrupt sources; counter CSRs from [performance counters](../../spec/execute/perf_trace.md).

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
