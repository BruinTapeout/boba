# OPT-5 Control-flow integrity: shadow stack & landing pads

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt5_cfi/` |
| Risk | High |
| Estimate | 6 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

Hardware shadow stack and landing-pad checks in the style of the Zicfiss and Zicfilp extensions, raising a trap on a violation.

## Later stages

A research-hook candidate: attacks blocked with it on and off are measurable on silicon.

## Depends on

Decode ([FE-3](../../spec/core-frontend/fe3_decode.md)), retire ([BE-4](../../spec/core-backend/be4_rob.md)), CSRs and traps ([EX-3](../../spec/execute/ex3_csr_trap.md)).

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
