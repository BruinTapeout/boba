# OPT-1 Accelerator: 2:4 sparse matmul engine

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt1_sparse_matmul/` |
| Risk | High |
| Estimate | 8 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

The org's 2:4 structured-sparse matrix-multiply engine as an isolated block with its own reset, coupled the way D10 decides (custom instructions or a decoupled stream front end), never in the boot path.

## Later stages

If it misses the gate, it moves to a cheap open shuttle as its own chip.

## Depends on

D10 by Feb 12; interface I12; area budget from PD.

## Interfaces

Produces: none

Consumes: [I12](../../interfaces/i12.md) Accelerator coupling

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
