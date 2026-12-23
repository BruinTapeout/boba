# FE-1 PC unit & L1 I-cache

| | |
|---|---|
| Group | Core frontend |
| Owner | _unassigned_ |
| DV owner | dv-core-1 |
| RTL folder | `rtl/core-frontend/fe1_pc_icache/` |
| Risk | High |
| Estimate | 6 weeks |
| Stub due | Jan 25: sequential fetch through a pass-through I$ to a behavioral memory |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

PC generation, the L1 I-cache with the geometry from D4 refilling through the arbiter, fetch into decode, redirect on a flush from retire, a predictor lookup on every fetch, and stopping fetch on a debug halt.

## Later stages

Prefetch and early redirect with checkpoints.

## Depends on

Arbiter refill port (I7); flush/redirect (I4); predictor interface ([FE-2](../../spec/core-frontend/fe2_bpred.md)); decode ([FE-3](../../spec/core-frontend/fe3_decode.md)); halt from the debug hooks (I19).

## Interfaces

Produces: none

Consumes: [I4](../../interfaces/i04.md) Flush and redirect from retire; [I7](../../interfaces/i07.md) Refill and MMIO ports into the arbiter; [I19](../../interfaces/i19.md) Debug hooks: halt, resume, single-step and status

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
