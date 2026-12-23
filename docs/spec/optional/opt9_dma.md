# OPT-9 DMA engine

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt9_dma/` |
| Risk | Med |
| Estimate | 5 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

A second bus master that moves data between memory and peripherals such as the UART without the core: a few channels programmed through registers, with an interrupt when a transfer finishes. Nothing keeps the D-cache coherent with it, so the owner works out how software sees DMA'd data: flush and invalidate, or uncached buffers.

## Later stages

Scatter-gather descriptors; feeding the accelerator ([OPT-1](../../spec/optional/opt1_sparse_matmul.md)).

## Depends on

A master port on Wishbone with arbitration from [PLAT-1](../../spec/platform/plat1_wishbone.md) (I1); main memory through the arbiter (I7); an interrupt line (I9); a D-cache flush or an uncached region ([MEM-4](../../spec/memory/mem4_dcache.md), I2).

## Interfaces

Produces: none

Consumes: none

<!-- Everything below is written by the bundle owner and reviewed by the group lead. -->

## Microarchitecture

_Owner: the structure, state, and how it handles stalls, flushes and reset._

## Ports

| Port | Width | Direction | Interface | Meaning |
|---|---|---|---|---|
| | | | | |

## Parameters

| Parameter | Default | Meaning |
|---|---|---|
| | | |

## Timing and latency

_Owner: cycles per operation, what is registered, the expected critical path._

## Verification notes

_DV owner: link the testplan, list what the stub's smoke test checks._

## Open questions

- 
