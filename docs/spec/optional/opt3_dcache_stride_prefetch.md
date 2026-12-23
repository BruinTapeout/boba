# OPT-3 D-cache stride prefetcher

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt3_dcache_stride_prefetch/` |
| Risk | Med |
| Estimate | 4 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

Detects strided load streams by PC and prefetches ahead into the D-cache.

## Later stages

Pairs naturally with the memory dependence predictor for a measured memory-system result.

## Depends on

[MEM-4](../../spec/memory/mem4_dcache.md)'s refill path; arbiter (I7); load PCs from [MEM-1](../../spec/memory/mem1_load_queue.md); counters from [EX-4](../../spec/execute/ex4_perf_trace.md).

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
