# OPT-4 Full debug module

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt4_debug_module/` |
| Risk | High |
| Estimate | 6 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

Halt, resume, single-step and register access through the JTAG TAP, on top of [PLAT-3](../../spec/platform/plat3_jtag.md)'s Stage 1 bus master.

## Later stages

Hardware breakpoints.

## Depends on

[PLAT-3](../../spec/platform/plat3_jtag.md)'s TAP; the core debug hooks ([FE-3](../../spec/core-frontend/fe3_decode.md), I19); debug CSRs ([EX-3](../../spec/execute/ex3_csr_trap.md)).

## Interfaces

Produces: none

Consumes: [I19](../../interfaces/i19.md) Debug hooks: halt, resume, single-step and status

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
