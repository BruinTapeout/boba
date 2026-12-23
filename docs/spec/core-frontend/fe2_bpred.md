# FE-2 Branch predictor: BTB & BHT

| | |
|---|---|
| Group | Core frontend |
| Owner | _unassigned_ |
| DV owner | dv-core-1 |
| RTL folder | `rtl/core-frontend/fe2_bpred/` |
| Risk | Low |
| Estimate | 3 weeks |
| Stub due | Jan 25: predict not-taken behind the real interface |
| Stage 1 due | Feb 26 |
| Stretch | Feb 26 to Apr 16: A return-address stack, or a second predictor switchable with the BHT, behind an enable bit that defaults off. It turns on only if it passes the Apr 23 gate. |

## Scope (from the bundle plan)

Branch target buffer and branch history table with the sizes and indexing from D3, updated from resolved branches.

## Later stages

Fancier prediction belongs to Stage 3.

## Depends on

Lookup from [FE-1](../../spec/core-frontend/fe1_pc_icache.md); resolution from [EX-2](../../spec/execute/ex2_int_exec.md); flush (I4).

## Interfaces

Produces: none

Consumes: [I4](../../interfaces/i04.md) Flush and redirect from retire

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
