# L1 D-Cache

<div class="bundle-meta">
<div><span>Group</span><b>Memory</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/memory/dcache/</code></b></div>
<div><span>Estimate</span><b>5 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

Data cache with the agreed cache geometry and the agreed write policy, serving the load and store queues and refilling through the arbiter; MMIO requests bypass it.

## Stub

Due Jan 25: pass-through to a behavioral memory behind the real interface.

## Later Stages

Non-blocking misses if Stage 2 needs them.

## Depends On

LSQ interface; arbiter; the cache geometry decision.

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
