# Process

The GitHub Project board is the record. Discord is for talking; if it isn't on the board or in a merged file, it hasn't been decided.

## Weekly rhythm

Days are suggestions; keep the order.

| When | Who | What |
|---|---|---|
| Sunday | Bundle owners | Update your bundle's tracking issue: one line on done, next, blocked; set Health on the board |
| Monday | Group leads | Group sync, 20 minutes, or async |
| Tuesday | Leads | Leads sync, 30 minutes: at-risk and blocked bundles, decisions needed, spec changes, nightly health |
| Wednesday | Chip lead | Decision hour: answer every decision due in the next two weeks |
| Thursday | DV and designers | Bug triage, 20 minutes: new P0 and P1 bugs get owners and dates |
| Friday | Infra lead | Tag main for the week (from Apr 2 the tag goes to PD) |
| Every morning | Regression sheriff | Assign each new nightly failure to an owner the same day |

## Pull requests

- Title starts with the bundle ID: `FE-3: decode CSR instructions`.
- CI must be green: docs build and NDA guard now; lint and smoke tests from IN-4.
- RTL changes need a code owner's approval **and** a `boba-dv` approval (repository ruleset).
- Squash-merge only, so anything removed in review never lands in main's history.

## Decisions

Open a **Decision** issue with the question, options, a recommendation and a needed-by date. The chip lead answers in the weekly decision hour; the answer goes into [decisions.md](decisions.md).

## Spec changes after a freeze

A PR labelled `spec-change` that edits the interface page and the RTL together. The interface's producer and every consumer approve.

## Bugs

| Priority | Meaning |
|---|---|
| P0 | Blocks the nightly or a milestone; blocks merges until fixed |
| P1 | Must be fixed before the Apr 23 gate |
| P2 | Can wait |

## Slips

A bundle marked at risk two weeks running goes to the leads sync, which picks one fix: cut scope from the cut list, add a helper (its DV owner or a finished peripheral owner), or move the date with the chip lead's OK.

Proposed cut list, in order (chip lead to confirm): optional bundles not started by Mar 8; FE-2's stretch predictor; EX-4's trace-buffer triggers (keep the buffer); chicken bits down to prediction and caching; PLAT-3 down to memory load and reset; FE-2 down to predict not-taken.
