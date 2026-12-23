# OPT-8 Memory dependence predictor

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt8_mdp/` |
| Risk | High |
| Estimate | 5 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

A basic predictor that decides which loads may issue ahead of older unresolved stores, trained on ordering violations that [MEM-1](../../spec/memory/mem1_load_queue.md) detects, with retire flushing on a violation. The design is the owner's to work out.

## Later stages

A research-hook candidate: performance with it on and off is measurable on silicon.

## Depends on

[MEM-1](../../spec/memory/mem1_load_queue.md)'s violation check (I16); [BE-4](../../spec/core-backend/be4_rob.md)'s flush; addresses from [MEM-3](../../spec/memory/mem3_agu_mmio.md); counters from [EX-4](../../spec/execute/ex4_perf_trace.md).

## Interfaces

Produces: [I16](../../interfaces/i16.md) Load-issue permission and ordering-violation reports (Stage 2)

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
