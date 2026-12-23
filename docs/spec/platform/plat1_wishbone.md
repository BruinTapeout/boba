# PLAT-1 Wishbone bus

| | |
|---|---|
| Group | Platform |
| Owner | _unassigned_ |
| DV owner | dv-soc-1 |
| RTL folder | `rtl/platform/plat1_wishbone/` |
| Risk | Med |
| Estimate | 3 weeks |
| Stub due | Jan 11: interface spec and behavioral model |
| Stage 1 due | Feb 12 |

!!! note
    Its model is due Jan 11, two weeks before everyone else's stub. Make this owner the Platform lead.

## Scope (from the bundle plan)

Wishbone interconnect, address decode from the memory map, and an error response for unmapped addresses.

## Later stages

Formal proofs of the arbiter; more masters if the accelerator joins.

## Depends on

Memory map (I2). Everything on the bus depends on this bundle.

## Interfaces

Produces: [I1](../../interfaces/i01.md) Wishbone bus signals and behavioral model

Consumes: [I2](../../interfaces/i02.md) Memory map, including cacheable and MMIO ranges; [I11](../../interfaces/i11.md) JTAG bus master and reset control; [I20](../../interfaces/i20.md) Chicken bits and observation registers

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
