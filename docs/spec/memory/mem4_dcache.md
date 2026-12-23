# MEM-4 L1 D-cache

| | |
|---|---|
| Group | Memory |
| Owner | _unassigned_ |
| DV owner | dv-mem-1 |
| RTL folder | `rtl/memory/mem4_dcache/` |
| Risk | High |
| Estimate | 5 weeks |
| Stub due | Jan 25: pass-through to a behavioral memory behind the real interface |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

Data cache with the geometry from D4 and the write policy from D16, serving the load and store queues and refilling through the arbiter; MMIO requests bypass it.

## Later stages

Non-blocking misses if Stage 2 needs them.

## Depends on

LSQ interface (I15); arbiter (I7); geometry (D4).

## Interfaces

Produces: [I15](../../interfaces/i15.md) Load and store queues to the D$

Consumes: [I7](../../interfaces/i07.md) Refill and MMIO ports into the arbiter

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
