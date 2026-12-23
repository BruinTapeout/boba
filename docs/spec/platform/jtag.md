# JTAG Debug

<div class="bundle-meta">
<div><span>Group</span><b>Platform</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/platform/jtag/</code></b></div>
<div><span>Estimate</span><b>6 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

!!! note
    Hardest Platform bundle: give it your strongest person.

## Scope

If the minimal JTAG option is chosen: a JTAG TAP that drives the Wishbone bus as a master to load main memory, poke registers and hold or release the core's reset.

## Stub

Due Jan 25: TAP controller reading an ID register.

## Later Stages

A full debug module (halt, single-step) in Stage 2, with debug mode in retire.

## Depends On

Wishbone master port; path into main memory; pins with PD.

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
