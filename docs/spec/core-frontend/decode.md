# Decode & Core Debug Hooks

<div class="bundle-meta">
<div><span>Group</span><b>Core Frontend</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/core-frontend/decode/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

The full Stage 1 ISA subset, including multiply/divide and CSR instructions, with an illegal-instruction flag. Then the core's debug hooks: a halt request that stops fetch and lets the ROB drain, resume, single-step (retire one instruction, then halt), and the current PC and halt status readable over the bus.

## Stub

Due Jan 25: ALU and immediate instructions.

## Later Stages

Custom instructions if the accelerator couples to the core; the full debug module ([debug module](../../spec/optional/debug_module.md)) builds on these hooks.

## Depends On

Fetch from [fetch](../../spec/core-frontend/pc_icache.md); packet to rename; single-step support in retire ([ROB](../../spec/core-backend/rob.md)); halt and resume from JTAG ([JTAG](../../spec/platform/jtag.md)) through the debug hooks; the ISA subset decision.

<!-- Everything below is written by the bundle owner and reviewed by the group lead. -->

## Microarchitecture

_To be written by the owner: the structure, its state, and how it handles stalls, flushes and reset._

## Ports

| Port | Width | Direction | Meaning |
|---|---|---|---|
| | | | |

## Parameters

| Parameter | Default | Meaning |
|---|---|---|
| | | |

## Timing and Latency

_To be written by the owner: cycles per operation, what is registered, the expected critical path._

## Verification

_To be written by the DV owner: the testplan, and what the stub's smoke test checks._

## Open Questions

- 
