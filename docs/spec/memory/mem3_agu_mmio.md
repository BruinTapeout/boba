# MEM-3 AGU, MMIO path & chicken bits

| | |
|---|---|
| Group | Memory |
| Owner | _unassigned_ |
| DV owner | dv-mem-1 |
| RTL folder | `rtl/memory/mem3_agu_mmio/` |
| Risk | Med |
| Estimate | 5 weeks |
| Stub due | Jan 25: address generation for loads and stores |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

First the AGU and the cacheable-or-MMIO check from the memory map, about a week. Then the MMIO path: MMIO loads and stores wait until they reach the ROB head, go to the arbiter non-speculatively, and return their result to retire; the core can't print over UART until this works. Then the chicken-bit and observation block on the bus: switches that turn off risky features on silicon (prediction, caching, every optional bundle's enable bit) and registers that read back key state, such as the retire count, the last retired PC and a watchdog that flags a stalled ROB.

## Later stages

More bits as optional bundles land.

## Depends on

Issue (I13); memory map (I2); queues (I6); head-of-ROB signal from retire ([BE-4](../../spec/core-backend/be4_rob.md)); arbiter MMIO port (I7); a disable input in every unit that has a switch (I20); the bit list (D13).

## Interfaces

Produces: [I6](../../interfaces/i06.md) AGU to the load and store queues; [I20](../../interfaces/i20.md) Chicken bits and observation registers

Consumes: [I2](../../interfaces/i02.md) Memory map, including cacheable and MMIO ranges; [I7](../../interfaces/i07.md) Refill and MMIO ports into the arbiter; [I13](../../interfaces/i13.md) Issue to the units and tag broadcast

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
