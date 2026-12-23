# Control-Flow Integrity: Shadow Stack & Landing Pads

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/cfi/</code></b></div>
<div><span>Estimate</span><b>6 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

Hardware shadow stack and landing-pad checks in the style of the Zicfiss and Zicfilp extensions, raising a trap on a violation.

## Later Stages

A research-hook candidate: attacks blocked with it on and off are measurable on silicon.

## Depends On

Decode ([decode](../../spec/core-frontend/decode.md)), retire ([ROB](../../spec/core-backend/rob.md)), CSRs and traps ([CSRs](../../spec/execute/csr_trap.md)).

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
