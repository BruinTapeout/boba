# Memory Arbiter, Main Memory & SRAM Wrapper

<div class="bundle-meta">
<div><span>Group</span><b>Memory</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/memory/mem_arbiter/</code></b></div>
<div><span>Estimate</span><b>4 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Feb 26</b></div>
</div>

## Scope

Arbiter between I$ refills, D$ refills and MMIO, routing MMIO to the Wishbone bus; the main-memory controller; the wrapper around Muse's SRAM macros.

## Stub

Due Jan 25: behavioral main memory the caches can test against.

## Later Stages

Nothing planned; external memory is out of Stage 1.

## Depends On

Muse's SRAM answer; refill and MMIO ports; Wishbone.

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
