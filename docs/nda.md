# NDA boundary

This repo is **public**. The TSMC PDK and everything produced from it are covered by the NDA everyone on PD signs, and stay on the UCLA server.

## Never in this repo (or Discord, or Claude)

- Standard-cell, IO-cell or SRAM macro names and their files: `.lib`, `.db`, `.lef`, `.gds`, `.cdl`
- Anything produced by running boba through the TSMC flow: gate-level netlists, `.def`, `.sdf`, `.spef`, timing, power, DRC and LVS reports
- Muse or TSMC documents, rule decks and datasheets

## Fine here

- RTL, testbenches, test programs, behavioral SRAM models we write ourselves
- Open-source flow scripts that don't reference the PDK
- Totals such as total area or worst slack, only if the PD lead confirms the NDA allows it

## The guard

`infra/scripts/nda_guard.py` runs on every PR and push. It blocks PDK file types and text matching `infra/nda_patterns.txt`. It is a seatbelt: it can't recognize everything, so the rule above still applies.

## If PDK data gets pushed

1. Tell the PD lead and the chip lead immediately.
2. Don't just delete it in a new commit: it stays in history. The PD lead rewrites history and asks GitHub support to purge cached views.
