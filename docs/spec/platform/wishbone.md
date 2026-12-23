# Wishbone Bus

<div class="bundle-meta">
<div><span>Group</span><b>Platform</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/platform/wishbone/</code></b></div>
<div><span>Estimate</span><b>3 weeks</b></div>
<div><span>Stub Due</span><b>Jan 11</b></div>
<div><span>Stage 1 Due</span><b>Feb 12</b></div>
</div>

!!! note
    Its model is due Jan 11, two weeks before everyone else's stub. Make this owner the Platform lead.

## Scope

Wishbone interconnect, address decode from the memory map, and an error response for unmapped addresses.

## Stub

Due Jan 11: interface spec and behavioral model.

## Later Stages

Formal proofs of the arbiter; more masters if the accelerator joins.

## Depends On

Memory map. Everything on the bus depends on this bundle.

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
