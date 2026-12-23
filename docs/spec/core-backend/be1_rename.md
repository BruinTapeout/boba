# BE-1 Rename: RAT, free list & recovery

| | |
|---|---|
| Group | Core backend |
| Owner | _unassigned_ |
| DV owner | dv-core-2 |
| RTL folder | `rtl/core-backend/be1_rename/` |
| Risk | High |
| Estimate | 5 weeks |
| Stub due | Jan 25: RAT and free list for ALU instructions |
| Stage 1 due | Mar 5 |

!!! note
    If another person joins, split this next: RAT and recovery, then free list.

## Scope (from the bundle plan)

Register alias table, free list, rename logic and RAT recovery on a flush at retire.

## Later stages

Checkpointed recovery for early redirect.

## Depends on

Packet from decode (I3); free-list return from retire ([BE-4](../../spec/core-backend/be4_rob.md)); stall from dispatch (I17); flush (I4).

## Interfaces

Produces: none

Consumes: [I3](../../interfaces/i03.md) Decoded instruction packet; [I4](../../interfaces/i04.md) Flush and redirect from retire; [I17](../../interfaces/i17.md) Dispatch allocation and free-entry counts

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
