# PLAT-2 Clock, reset & boot

| | |
|---|---|
| Group | Platform |
| Owner | _unassigned_ |
| DV owner | dv-soc-2 |
| RTL folder | `rtl/platform/plat2_clk_rst_boot/` |
| Risk | Med |
| Estimate | 4 weeks |
| Stub due | Jan 25: reset synchronizers and reset sequencing |
| Stage 1 due | Feb 26 |

## Scope (from the bundle plan)

Reset synchronizers and sequencing, clock input and any dividers (D9), core reset hold and release, and the boot ROM and boot sequence (D8).

## Later stages

Clock gating, if power matters.

## Depends on

Clock source with PD (D9); boot source (D8); reset control from JTAG (I11).

## Interfaces

Produces: [I10](../../interfaces/i10.md) Clock and reset distribution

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
