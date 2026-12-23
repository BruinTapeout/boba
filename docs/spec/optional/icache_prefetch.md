# I-Cache Next-Line Prefetcher

<div class="bundle-meta">
<div><span>Group</span><b>Optional</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/optional/icache_prefetch/</code></b></div>
<div><span>Estimate</span><b>3 weeks</b></div>
<div><span>Feature Complete</span><b>Apr 16</b></div>
</div>

!!! info "Optional"
    Starts once its owner's main work is on track, sits behind an enable bit that defaults off, and goes on the chip only if it passes the Apr 23 gate.

## Scope

Prefetches the next cache line on an I-cache miss or a sequential fetch, through the arbiter's refill port.

## Later Stages

Smarter prefetch only if counters show it pays.

## Depends On

[Fetch](../../spec/core-frontend/pc_icache.md)'s refill path; arbiter; counters from [performance counters](../../spec/execute/perf_trace.md) to measure it.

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
