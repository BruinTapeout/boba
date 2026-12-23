# OPT-7 Instruction buffer (fetch queue)

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt7_ibuffer/` |
| Risk | Low |
| Estimate | 3 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

A small queue between fetch and decode that keeps fetch running while rename stalls and keeps decode fed through an I-cache miss. Stage 1 uses a plain stall-able register in its place.

## Later stages

Wider fetch if counters show the frontend starving the core.

## Depends on

The [FE-1](../../spec/core-frontend/fe1_pc_icache.md) to [FE-3](../../spec/core-frontend/fe3_decode.md) boundary; counters from [EX-4](../../spec/execute/ex4_perf_trace.md) to measure it.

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
