# BE-3 Issue queue: wakeup & select

| | |
|---|---|
| Group | Core backend |
| Owner | _unassigned_ |
| DV owner | dv-core-2 |
| RTL folder | `rtl/core-backend/be3_issue_queue/` |
| Risk | High |
| Estimate | 5 weeks |
| Stub due | Jan 25: one queue, ALU instructions only |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

Issue-queue entries, wakeup on tag broadcast, and select per functional unit, including issue of loads and stores to the AGU.

## Later stages

More queues or wider select as sizes grow (D2).

## Depends on

Allocation from [BE-2](../../spec/core-backend/be2_dispatch.md) (I17); issue port to the units (I13).

## Interfaces

Produces: [I13](../../interfaces/i13.md) Issue to the units and tag broadcast

Consumes: [I4](../../interfaces/i04.md) Flush and redirect from retire; [I17](../../interfaces/i17.md) Dispatch allocation and free-entry counts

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
