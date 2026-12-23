# TOP Chip top & integration

| | |
|---|---|
| Group | Chip top & FPGA |
| Owner | _unassigned_ |
| DV owner | dv-soc-4 |
| RTL folder | `rtl/chip-top/top_chip_top/` |
| Risk | Med |
| Stage 1 due | Apr 2 |

## Scope (from the bundle plan)

Owned by the chip lead, who also steps into whichever bundle falls behind: the chip top, the pad-facing ports with PD, integration of every group, and the M5 test.

## Later stages

Integration of any Stage 2 features that pass the gate.

## Depends on

Every group's Stage 1 RTL; pad plan from PD.

## Interfaces

Produces: none

Consumes: [I1](../../interfaces/i01.md) Wishbone bus signals and behavioral model; [I11](../../interfaces/i11.md) JTAG bus master and reset control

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
