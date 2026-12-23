# PLAT-3 JTAG debug

| | |
|---|---|
| Group | Platform |
| Owner | _unassigned_ |
| DV owner | dv-soc-2 |
| RTL folder | `rtl/platform/plat3_jtag/` |
| Risk | High |
| Estimate | 6 weeks |
| Stub due | Jan 25: TAP controller reading an ID register |
| Stage 1 due | Mar 5 |

!!! note
    Hardest Platform bundle: give it your strongest person.

## Scope (from the bundle plan)

If D7 picks the minimal option: a JTAG TAP that drives the Wishbone bus as a master to load main memory, poke registers and hold or release the core's reset.

## Later stages

A full debug module (halt, single-step) in Stage 2, with debug mode in retire.

## Depends on

Wishbone master port (I1); path into main memory (D5); pins with PD.

## Interfaces

Produces: [I11](../../interfaces/i11.md) JTAG bus master and reset control

Consumes: [I1](../../interfaces/i01.md) Wishbone bus signals and behavioral model; [I19](../../interfaces/i19.md) Debug hooks: halt, resume, single-step and status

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
