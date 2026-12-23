# OPT-6 SPI controller

| | |
|---|---|
| Group | Optional |
| Owner | _unassigned_ |
| DV owner | owner, reviewed at the gate |
| RTL folder | `rtl/optional/opt6_spi/` |
| Risk | Low |
| Estimate | 3 weeks |
| Feature complete | Apr 16 |
| Earliest start | Mar 8 |

## Scope (from the bundle plan)

A Wishbone SPI master for flash or sensors, following the peripheral interface standard.

## Later stages

Boot from SPI flash if the boot ROM learns to.

## Depends on

Bus (I1); pins only with PD sign-off.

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
