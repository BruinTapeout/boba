# EX-1 Physical register file & bypass

| | |
|---|---|
| Group | Execute & CSRs |
| Owner | _unassigned_ |
| DV owner | dv-core-4 |
| RTL folder | `rtl/execute/ex1_prf_bypass/` |
| Risk | Med |
| Estimate | 4 weeks |
| Stub due | Jan 25: register file reads and writes, no bypass |
| Stage 1 due | Feb 26 |

## Scope (from the bundle plan)

Physical register file with the ports D2 implies, plus the bypass network for every unit's writeback.

## Later stages

More ports as the width grows.

## Depends on

Issue (I13); writebacks from [EX-2](../../spec/execute/ex2_int_exec.md) and the load queue.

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
