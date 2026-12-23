# ROB, Retire & Flush

<div class="bundle-meta">
<div><span>Group</span><b>Core Backend</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/core-backend/rob/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

Reorder buffer with in-order retire: completion and exception status from the units, mispredict flush at the head, trap entry with [CSRs](../../spec/execute/csr_trap.md), free-list return, the store-retire signal, the head-of-ROB signal [AGU](../../spec/memory/agu_mmio.md) uses for MMIO, single-step and drain support for the debug hooks, and the retire event the commit log ([dispatch](../../spec/core-backend/dispatch.md)) reads.

## Stub

Due Jan 25: allocate, complete and retire ALU instructions in order.

## Later Stages

Stage 2: flush on a memory-ordering violation for [memory dependence predictor](../../spec/optional/mdp.md), reusing the mispredict flush; the full debug module ([debug module](../../spec/optional/debug_module.md)).

## Depends On

Allocation from [dispatch](../../spec/core-backend/dispatch.md); completion from execute and memory; flush/redirect out; trap reporting; retire event to the commit log.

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
