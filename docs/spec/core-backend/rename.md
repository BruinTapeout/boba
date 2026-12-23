# Rename: RAT, Free List & Recovery

<div class="bundle-meta">
<div><span>Group</span><b>Core Backend</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/core-backend/rename/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

!!! note
    If another person joins, split this next: RAT and recovery, then free list.

## Scope

Register alias table, free list, rename logic and RAT recovery on a flush at retire.

## Stub

Due Jan 25: RAT and free list for ALU instructions.

## Later Stages

Checkpointed recovery for early redirect.

## Depends On

Packet from decode; free-list return from retire ([ROB](../../spec/core-backend/rob.md)); stall from dispatch; flush.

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
