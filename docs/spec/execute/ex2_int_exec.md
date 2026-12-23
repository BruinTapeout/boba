# EX-2 Integer execute: ALU, pipelined mul/div, mispredict detection

| | |
|---|---|
| Group | Execute & CSRs |
| Owner | _unassigned_ |
| DV owner | dv-core-4 |
| RTL folder | `rtl/execute/ex2_int_exec/` |
| Risk | Med |
| Estimate | 5 weeks |
| Stub due | Jan 25: ALU operations, with a behavioral multiply behind the real interface |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

ALU, a pipelined multiplier and a divider, branch resolution and mispredict detection, with the predictor update and the mispredict flag to retire.

## Later stages

A faster divider if timing allows.

## Depends on

Issue (I13); writeback to [EX-1](../../spec/execute/ex1_prf_bypass.md); predictor update ([FE-2](../../spec/core-frontend/fe2_bpred.md)); mispredict to [BE-4](../../spec/core-backend/be4_rob.md); ISA subset (D1).

## Interfaces

Produces: none

Consumes: [I13](../../interfaces/i13.md) Issue to the units and tag broadcast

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
