# Full Debug Module

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/debug_module/</code></b></div>
<div><span>Estimate</span><b>6 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

Halt, resume, single-step and register access through the JTAG TAP, on top of [JTAG](../../spec/platform/jtag.md)'s Stage 1 bus master.

## Later Stages

Hardware breakpoints.

## Depends On

[JTAG](../../spec/platform/jtag.md)'s TAP; the core debug hooks ([decode](../../spec/core-frontend/decode.md)); debug CSRs ([CSRs](../../spec/execute/csr_trap.md)).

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
