# EX-3 CSRs, traps & interrupt tables

| | |
|---|---|
| Group | Execute & CSRs |
| Owner | _unassigned_ |
| DV owner | dv-core-3 |
| RTL folder | `rtl/execute/ex3_csr_trap/` |
| Risk | High |
| Estimate | 5 weeks |
| Stub due | Jan 25: reads and writes for a handful of CSRs |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

CSR file, trap and interrupt tables, trap-cause reporting to retire, and interrupt inputs from the peripherals.

## Later stages

Debug CSRs for a Stage 2 debug module.

## Depends on

Trap reporting to retire (I14); interrupt lines (I9); interrupt sources (D6); counter CSRs from [EX-4](../../spec/execute/ex4_perf_trace.md).

## Interfaces

Produces: [I14](../../interfaces/i14.md) Trap and exception reporting to retire

Consumes: [I9](../../interfaces/i09.md) Interrupt lines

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
