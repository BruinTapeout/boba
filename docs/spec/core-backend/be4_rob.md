# BE-4 ROB, retire & flush

| | |
|---|---|
| Group | Core backend |
| Owner | _unassigned_ |
| DV owner | dv-core-3 |
| RTL folder | `rtl/core-backend/be4_rob/` |
| Risk | High |
| Estimate | 5 weeks |
| Stub due | Jan 25: allocate, complete and retire ALU instructions in order |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

Reorder buffer with in-order retire: completion and exception status from the units, mispredict flush at the head, trap entry with [EX-3](../../spec/execute/ex3_csr_trap.md), free-list return, the store-retire signal, the head-of-ROB signal [MEM-3](../../spec/memory/mem3_agu_mmio.md) uses for MMIO, single-step and drain support for the debug hooks (I19), and the retire event the commit log ([BE-2](../../spec/core-backend/be2_dispatch.md)) reads.

## Later stages

Stage 2: flush on a memory-ordering violation for [OPT-8](../../spec/optional/opt8_mdp.md), reusing the mispredict flush; the full debug module ([OPT-4](../../spec/optional/opt4_debug_module.md)).

## Depends on

Allocation from [BE-2](../../spec/core-backend/be2_dispatch.md) (I17); completion from execute and memory; flush/redirect out (I4); trap reporting (I14); retire event to the commit log (I8).

## Interfaces

Produces: [I4](../../interfaces/i04.md) Flush and redirect from retire

Consumes: [I14](../../interfaces/i14.md) Trap and exception reporting to retire; [I16](../../interfaces/i16.md) Load-issue permission and ordering-violation reports (Stage 2); [I17](../../interfaces/i17.md) Dispatch allocation and free-entry counts; [I19](../../interfaces/i19.md) Debug hooks: halt, resume, single-step and status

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
