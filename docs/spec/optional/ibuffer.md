# Instruction Buffer (Fetch Queue)

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/ibuffer/</code></b></div>
<div><span>Estimate</span><b>3 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

A small queue between fetch and decode that keeps fetch running while rename stalls and keeps decode fed through an I-cache miss. Stage 1 uses a plain stall-able register in its place.

## Later Stages

Wider fetch if counters show the frontend starving the core.

## Depends On

The [fetch](../../spec/core-frontend/pc_icache.md) to [decode](../../spec/core-frontend/decode.md) boundary; counters from [performance counters](../../spec/execute/perf_trace.md) to measure it.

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
