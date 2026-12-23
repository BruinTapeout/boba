# AGU, MMIO Path & Chicken Bits

<div class="bundle-meta">
<div><span>Group</span><b>Memory</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/memory/agu_mmio/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

First the AGU and the cacheable-or-MMIO check from the memory map, about a week. Then the MMIO path: MMIO loads and stores wait until they reach the ROB head, go to the arbiter non-speculatively, and return their result to retire; the core can't print over UART until this works. Then the chicken-bit and observation block on the bus: switches that turn off risky features on silicon (prediction, caching, every optional bundle's enable bit) and registers that read back key state, such as the retire count, the last retired PC and a watchdog that flags a stalled ROB.

## Stub

Due Jan 25: address generation for loads and stores.

## Later Stages

More bits as optional bundles land.

## Depends On

Issue port; memory map; queues; head-of-ROB signal from retire ([ROB](../../spec/core-backend/rob.md)); arbiter MMIO port; a disable input in every unit that has a switch; the bit list.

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
