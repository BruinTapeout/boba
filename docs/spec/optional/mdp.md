# Memory Dependence Predictor

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/mdp/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

A basic predictor that decides which loads may issue ahead of older unresolved stores, trained on ordering violations that [load queue](../../spec/memory/load_queue.md) detects, with retire flushing on a violation. The design is the owner's to work out.

## Later Stages

A research-hook candidate: performance with it on and off is measurable on silicon.

## Depends On

[Load queue](../../spec/memory/load_queue.md)'s violation check; [ROB](../../spec/core-backend/rob.md)'s flush; addresses from [AGU](../../spec/memory/agu_mmio.md); counters from [performance counters](../../spec/execute/perf_trace.md).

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
