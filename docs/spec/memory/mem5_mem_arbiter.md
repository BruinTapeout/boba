# MEM-5 Memory arbiter, main memory & SRAM wrapper

| | |
|---|---|
| Group | Memory |
| Owner | _unassigned_ |
| DV owner | dv-mem-2 |
| RTL folder | `rtl/memory/mem5_mem_arbiter/` |
| Risk | Med |
| Estimate | 4 weeks |
| Stub due | Jan 25: behavioral main memory the caches can test against |
| Stage 1 due | Feb 26 |

## Scope (from the bundle plan)

Arbiter between I$ refills, D$ refills and MMIO, routing MMIO to the Wishbone bus; the main-memory controller; the wrapper around Muse's SRAM macros.

## Later stages

Nothing planned; external memory is out of Stage 1.

## Depends on

Muse's SRAM answer (D5); refill and MMIO ports (I7); Wishbone (I1).

## Interfaces

Produces: [I7](../../interfaces/i07.md) Refill and MMIO ports into the arbiter

Consumes: [I1](../../interfaces/i01.md) Wishbone bus signals and behavioral model; [I2](../../interfaces/i02.md) Memory map, including cacheable and MMIO ranges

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
