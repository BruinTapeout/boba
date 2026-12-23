# PC Unit & L1 I-Cache

<div class="bundle-meta">
<div><span>Group</span><b>Core Frontend</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/core-frontend/pc_icache/</code></b></div>
<div><span>Estimate</span><b>6 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Mar 5</b></div>
</div>

## Scope

PC generation, the L1 I-cache with the agreed cache geometry refilling through the arbiter, fetch into decode, redirect on a flush from retire, a predictor lookup on every fetch, and stopping fetch on a debug halt.

## Stub

Due Jan 25: sequential fetch through a pass-through I$ to a behavioral memory.

## Later Stages

Prefetch and early redirect with checkpoints.

## Depends On

Arbiter refill port; flush/redirect; predictor interface ([branch predictor](../../spec/core-frontend/bpred.md)); decode ([decode](../../spec/core-frontend/decode.md)); halt from the debug hooks.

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
