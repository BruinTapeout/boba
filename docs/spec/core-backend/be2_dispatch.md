# BE-2 Dispatch & commit log

| | |
|---|---|
| Group | Core backend |
| Owner | _unassigned_ |
| DV owner | dv-core-2 |
| RTL folder | `rtl/core-backend/be2_dispatch/` |
| Risk | Med |
| Estimate | 5 weeks |
| Stub due | Jan 25: allocate ROB and issue-queue entries for ALU instructions, stall when full, and log PC and destination register at retire |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

First, allocation: ROB, issue-queue, load-queue and store-queue entries for each renamed instruction, in order and as many per cycle as D2's width allows, stalling rename when any structure is full. Most of the work is the handshakes with [BE-3](../../spec/core-backend/be3_issue_queue.md), [BE-4](../../spec/core-backend/be4_rob.md) and the queues, and getting stall and flush right in the same cycle. Then the commit log: a side table indexed by ROB entry, written at dispatch (PC, instruction bits, register numbers) and at writeback (result, memory address and data), read out at retire as the RVFI-style port that ISS comparison, riscv-formal and the trace buffer use.

## Later stages

Wider dispatch as D2 grows; a pipeline-trace output (Konata) from the same table.

## Depends on

Rename output; free-entry counts from [BE-3](../../spec/core-backend/be3_issue_queue.md), [BE-4](../../spec/core-backend/be4_rob.md), [MEM-1](../../spec/memory/mem1_load_queue.md) and [MEM-2](../../spec/memory/mem2_store_queue.md) (I17); flush (I4); the retire event from [BE-4](../../spec/core-backend/be4_rob.md); results from execute and memory.

## Interfaces

Produces: [I8](../../interfaces/i08.md) Commit log (RVFI-style); [I17](../../interfaces/i17.md) Dispatch allocation and free-entry counts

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
