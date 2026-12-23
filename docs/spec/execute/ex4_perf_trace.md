# EX-4 Performance counters & trace buffer

| | |
|---|---|
| Group | Execute & CSRs |
| Owner | _unassigned_ |
| DV owner | dv-core-3 |
| RTL folder | `rtl/execute/ex4_perf_trace/` |
| Risk | Med |
| Estimate | 5 weeks |
| Stub due | Jan 25: cycle and retired-instruction counters |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

First the counters: cycle, retired-instruction and event counters (the events D12 picks, such as mispredicts, cache misses and stalls) wired from every group and readable as CSRs, so silicon results can be measured. Then the trace buffer: the last few hundred retired instructions from the commit log, held in a small buffer on the bus so the JTAG bus master can read it after a hang, with a freeze trigger on a PC match, a trap or [MEM-3](../../spec/memory/mem3_agu_mmio.md)'s stalled-ROB watchdog. Its depth is set by PD's area budget.

## Later stages

More events as Stage 2 features land, such as the memory dependence predictor's accuracy; PC sampling every N events for profiling on silicon.

## Depends on

Event signals from every group (I18); CSR access through [EX-3](../../spec/execute/ex3_csr_trap.md); event list (D12); commit log from [BE-2](../../spec/core-backend/be2_dispatch.md) (I8); a bus slave port (I1); the watchdog from [MEM-3](../../spec/memory/mem3_agu_mmio.md); JTAG reads through [PLAT-3](../../spec/platform/plat3_jtag.md); area from PD.

## Interfaces

Produces: [I18](../../interfaces/i18.md) Performance event signals

Consumes: [I8](../../interfaces/i08.md) Commit log (RVFI-style)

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
