# CHIP-1 FPGA prototype

| | |
|---|---|
| Group | Chip top & FPGA |
| Owner | _unassigned_ |
| DV owner | dv-soc-4 |
| RTL folder | `fpga/` |
| Risk | Med |
| Estimate | 6 weeks |
| Stub due | Jan 25: board brought up, UART echo from a test design |
| Stage 1 due | Apr 16 |

!!! note
    Separate track: its window spans finals and spring break, so its slack looks larger than it is.

## Scope (from the bundle plan)

FPGA build of the Stage 1 SoC with the SRAM macro swapped for FPGA memory, booting the same test programs as simulation.

## Later stages

Runs the Stage 2 candidates before the Apr 23 gate.

## Depends on

Board choice (D11); Stage 1 RTL from every group; test programs from dv-soc-4.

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
