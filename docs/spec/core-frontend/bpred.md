# Branch Predictor: BTB & BHT

<div class="bundle-meta">
<div><span>Group</span><b>Core Frontend</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/core-frontend/bpred/</code></b></div>
<div><span>Estimate</span><b>3 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Feb 26</b></div>
</div>

## Scope

Branch target buffer and branch history table with the agreed sizes and indexing, updated from resolved branches.

## Stub

Due Jan 25: predict not-taken behind the real interface.

## Stretch Goal

Feb 26 to Apr 16: A return-address stack, or a second predictor switchable with the BHT, behind an enable bit that defaults off. It turns on only if it passes the Apr 23 gate.

## Later Stages

Fancier prediction belongs to Stage 3.

## Depends On

Lookup from [fetch](../../spec/core-frontend/pc_icache.md); resolution from [integer execute](../../spec/execute/int_exec.md); flush.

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
