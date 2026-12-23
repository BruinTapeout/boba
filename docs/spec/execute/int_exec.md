# Integer Execute: ALU, Pipelined Mul/Div, Mispredict Detection

<div class="bundle-meta">
<div><span>Group</span><b>Execute & CSRs</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/execute/int_exec/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

ALU, a pipelined multiplier and a divider, branch resolution and mispredict detection, with the predictor update and the mispredict flag to retire.

## Stub

Due Jan 25: ALU operations, with a behavioral multiply behind the real interface.

## Later Stages

A faster divider if timing allows.

## Depends On

Issue port; writeback to [register file](../../spec/execute/prf_bypass.md); predictor update ([branch predictor](../../spec/core-frontend/bpred.md)); mispredict to [ROB](../../spec/core-backend/rob.md); the ISA subset decision.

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
