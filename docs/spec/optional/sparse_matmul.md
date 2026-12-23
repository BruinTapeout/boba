# Accelerator: 2:4 Sparse Matmul Engine

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/sparse_matmul/</code></b></div>
<div><span>Estimate</span><b>8 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

The org's 2:4 structured-sparse matrix-multiply engine as an isolated block with its own reset, coupled the way the research-hook decision says (custom instructions or a decoupled stream front end), never in the boot path.

## Later Stages

If it misses the gate, it moves to a cheap open shuttle as its own chip.

## Depends On

the research-hook decision by Feb 12; its interface to the core; area budget from PD.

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
