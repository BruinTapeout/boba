# OPT-2 I-cache next-line prefetcher

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt2_icache_prefetch/` |
| Risk | Low |
| Estimate | 3 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

Prefetches the next cache line on an I-cache miss or a sequential fetch, through the arbiter's refill port.

## Later stages

Smarter prefetch only if counters show it pays.

## Depends on

[FE-1](../../spec/core-frontend/fe1_pc_icache.md)'s refill path; arbiter (I7); counters from [EX-4](../../spec/execute/ex4_perf_trace.md) to measure it.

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
