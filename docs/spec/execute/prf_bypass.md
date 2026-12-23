# Physical Register File & Bypass

<div class="bundle-meta">
<div><span>Group</span><b>Execute & CSRs</b></div>
<div><span>Owner</span><b>Unassigned</b></div>
<div><span>DV Owner</span><b>Unassigned</b></div>
<div><span>Folder</span><b><code>rtl/execute/prf_bypass/</code></b></div>
<div><span>Estimate</span><b>4 weeks</b></div>
<div><span>Stub Due</span><b>Jan 25</b></div>
<div><span>Stage 1 Due</span><b>Feb 26</b></div>
</div>

## Scope

Physical register file with the ports the widths require, plus the bypass network for every unit's writeback.

## Stub

Due Jan 25: register file reads and writes, no bypass.

## Later Stages

More ports as the width grows.

## Depends On

Issue port; writebacks from [integer execute](../../spec/execute/int_exec.md) and the load queue.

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
