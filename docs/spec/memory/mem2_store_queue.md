# MEM-2 Store queue

| | |
|---|---|
| Group | Memory |
| Owner | _unassigned_ |
| DV owner | dv-mem-1 |
| RTL folder | `rtl/memory/mem2_store_queue/` |
| Risk | Med |
| Estimate | 4 weeks |
| Stub due | Jan 25: stores drain at retire to a behavioral memory |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

Store queue capturing addresses and data, draining to the D$ after retire.

## Later stages

Forwarding to loads in Stage 2.

## Depends on

Allocation from [BE-2](../../spec/core-backend/be2_dispatch.md) (I17); addresses from the AGU (I6); retire signal ([BE-4](../../spec/core-backend/be4_rob.md)); D$ write port (I15).

## Interfaces

Produces: none

Consumes: [I4](../../interfaces/i04.md) Flush and redirect from retire; [I6](../../interfaces/i06.md) AGU to the load and store queues; [I15](../../interfaces/i15.md) Load and store queues to the D$; [I17](../../interfaces/i17.md) Dispatch allocation and free-entry counts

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
