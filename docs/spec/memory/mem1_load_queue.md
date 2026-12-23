# MEM-1 Load queue

| | |
|---|---|
| Group | Memory |
| Owner | _unassigned_ |
| DV owner | dv-mem-1 |
| RTL folder | `rtl/memory/mem1_load_queue/` |
| Risk | Med |
| Estimate | 4 weeks |
| Stub due | Jan 25: loads in program order to a behavioral memory |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

Load queue with no memory disambiguation (loads wait for older store addresses) and load writeback to the register file.

## Later stages

Stage 2: the ordering-violation check that the memory dependence predictor ([OPT-8](../../spec/optional/opt8_mdp.md)) trains on (a store resolving its address finds younger loads that already ran), and store-to-load forwarding.

## Depends on

Allocation from [BE-2](../../spec/core-backend/be2_dispatch.md) (I17); addresses from the AGU (I6); the store queue; D$ read port (I15); writeback to [EX-1](../../spec/execute/ex1_prf_bypass.md).

## Interfaces

Produces: none

Consumes: [I4](../../interfaces/i04.md) Flush and redirect from retire; [I6](../../interfaces/i06.md) AGU to the load and store queues; [I15](../../interfaces/i15.md) Load and store queues to the D$; [I16](../../interfaces/i16.md) Load-issue permission and ordering-violation reports (Stage 2); [I17](../../interfaces/i17.md) Dispatch allocation and free-entry counts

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
