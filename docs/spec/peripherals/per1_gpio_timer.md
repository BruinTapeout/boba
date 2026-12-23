# PER-1 GPIO & timer

| | |
|---|---|
| Group | Peripherals |
| Owner | _unassigned_ |
| DV owner | dv-soc-3 |
| RTL folder | `rtl/peripherals/per1_gpio_timer/` |
| Risk | Low |
| Estimate | 3 weeks |
| Stub due | Jan 25: registers readable and writable over the bus model |
| Stage 1 due | Feb 26 |

## Scope (from the bundle plan)

Wishbone slaves with generated registers: GPIO direction and data, and a timer with compare and an interrupt.

## Later stages

Owner moves to PD around April.

## Depends on

Peripheral interface standard; bus model (I1); interrupt line (I9).

## Interfaces

Produces: [I9](../../interfaces/i09.md) Interrupt lines

Consumes: [I1](../../interfaces/i01.md) Wishbone bus signals and behavioral model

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
