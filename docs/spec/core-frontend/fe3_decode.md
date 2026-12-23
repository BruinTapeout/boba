# FE-3 Decode & core debug hooks

| | |
|---|---|
| Group | Core frontend |
| Owner | _unassigned_ |
| DV owner | dv-core-1 |
| RTL folder | `rtl/core-frontend/fe3_decode/` |
| Risk | Med |
| Estimate | 5 weeks |
| Stub due | Jan 25: ALU and immediate instructions |
| Stage 1 due | Mar 5 |

## Scope (from the bundle plan)

The full Stage 1 ISA subset from D1, including multiply/divide and CSR instructions, with an illegal-instruction flag. Then the core's debug hooks: a halt request that stops fetch and lets the ROB drain, resume, single-step (retire one instruction, then halt), and the current PC and halt status readable over the bus.

## Later stages

Custom instructions if the accelerator couples to the core (D10); the full debug module ([OPT-4](../../spec/optional/opt4_debug_module.md)) builds on these hooks.

## Depends on

Fetch from [FE-1](../../spec/core-frontend/fe1_pc_icache.md); packet to rename (I3); single-step support in retire ([BE-4](../../spec/core-backend/be4_rob.md)); halt and resume from JTAG ([PLAT-3](../../spec/platform/plat3_jtag.md)) through I19; ISA subset (D1).

## Interfaces

Produces: [I3](../../interfaces/i03.md) Decoded instruction packet; [I19](../../interfaces/i19.md) Debug hooks: halt, resume, single-step and status

Consumes: [I12](../../interfaces/i12.md) Accelerator coupling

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
