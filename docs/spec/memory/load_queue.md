# Load Queue

<div class="bundle-meta">
<div><span>Group</span><b>Memory</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/memory/load_queue/</code></b></div>
<div><span>Estimate</span><b>4 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

Load queue with no memory disambiguation (loads wait for older store addresses) and load writeback to the register file.

## Stub

Due Jan 25: loads in program order to a behavioral memory.

## Later Stages

Stage 2: the ordering-violation check that the memory dependence predictor ([memory dependence predictor](../../spec/optional/mdp.md)) trains on (a store resolving its address finds younger loads that already ran), and store-to-load forwarding.

## Depends On

Allocation from [dispatch](../../spec/core-backend/dispatch.md); addresses from the AGU; the store queue; D$ read port; writeback to [register file](../../spec/execute/prf_bypass.md).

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
