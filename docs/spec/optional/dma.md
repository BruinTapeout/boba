# DMA Engine

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/dma/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

A second bus master that moves data between memory and peripherals such as the UART without the core: a few channels programmed through registers, with an interrupt when a transfer finishes. Nothing keeps the D-cache coherent with it, so the owner works out how software sees DMA'd data: flush and invalidate, or uncached buffers.

## Later Stages

Scatter-gather descriptors; feeding the accelerator ([accelerator](../../spec/optional/sparse_matmul.md)).

## Depends On

A master port on Wishbone with arbitration from [Wishbone bus](../../spec/platform/wishbone.md); main memory through the arbiter; an interrupt line; a D-cache flush or an uncached region ([D-cache](../../spec/memory/dcache.md)).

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
