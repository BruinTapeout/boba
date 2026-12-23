# Dispatch & Commit Log

<div class="bundle-meta">
<div><span>Group</span><b>Core Backend</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/core-backend/dispatch/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

First, allocation: ROB, issue-queue, load-queue and store-queue entries for each renamed instruction, in order and as many per cycle as the dispatch width allows, stalling rename when any structure is full. Most of the work is the handshakes with [issue queue](../../spec/core-backend/issue_queue.md), [ROB](../../spec/core-backend/rob.md) and the queues, and getting stall and flush right in the same cycle. Then the commit log: a side table indexed by ROB entry, written at dispatch (PC, instruction bits, register numbers) and at writeback (result, memory address and data), read out at retire as the RVFI-style port that ISS comparison, riscv-formal and the trace buffer use.

## Stub

Due Jan 25: allocate ROB and issue-queue entries for ALU instructions, stall when full, and log PC and destination register at retire.

## Later Stages

Wider dispatch if the widths grow; a pipeline-trace output (Konata) from the same table.

## Depends On

Rename output; free-entry counts from [issue queue](../../spec/core-backend/issue_queue.md), [ROB](../../spec/core-backend/rob.md), [load queue](../../spec/memory/load_queue.md) and [store queue](../../spec/memory/store_queue.md); flush; the retire event from [ROB](../../spec/core-backend/rob.md); results from execute and memory.

<!-- Everything below is written by the bundle owner and reviewed by the group lead. -->

## Microarchitecture

_To be written by the owner: the structure, its state, and how it handles stalls, flushes and reset._

## Ports

| Port | Width | Direction | Meaning |
|---|---|---|---|
| | | | |

## Parameters

| Parameter | Default | Meaning |
|---|---|---|
| | | |

## Timing and Latency

_To be written by the owner: cycles per operation, what is registered, the expected critical path._

## Verification

_To be written by the DV owner: the testplan, and what the stub's smoke test checks._

## Open Questions

- 
