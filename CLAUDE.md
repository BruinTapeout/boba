# boba: notes for Claude

boba is a student chip: an out-of-order RISC-V core and SoC on a TSMC 180nm shuttle (Muse Semiconductor). This repo holds the RTL, DV, software and the spec. Physical design happens on a private UCLA server, not here.

## Hard rules

1. **NDA.** Never write, paste, summarize or commit anything derived from the TSMC PDK or Muse's NDA material: standard-cell or SRAM macro names, `.lib/.lef/.gds/.sdf/.spef` content, datasheets, DRC/LVS or timing reports from the TSMC flow. If someone pastes such content, stop and say it can't be used here. `infra/scripts/nda_guard.py` runs in CI.
2. **Architecture belongs to the owners.** Don't choose microarchitecture, structure sizes, widths, protocols or timing for a bundle. If a change needs an architecture decision that hasn't been made, say which one and stop; the chip lead makes the call.
3. **Interfaces between bundles change only with the producer's and every consumer's agreement**, through a PR whose title starts with `spec-change:` and that tags all of them.

## Where things are

- Bundle data (names, owners, dates, scope): `infra/bundles.yaml`. Regenerate index pages with `make docs`.
- Bundle RTL: `rtl/<group>/<bundle>/`; its spec: `docs/spec/<group>/<bundle>.md`.
- Scripts and docs config: `infra/`.

## Conventions

- PR titles and commit subjects start with the bundle's folder name: `agu_mmio: add MMIO head-of-ROB wait`.
- One SystemVerilog module per file, file named after the module. A full style guide comes later.
- Testbenches are SystemVerilog/UVM under `dv/`, run on the UCLA server's commercial simulator.
- RTL must pass `make lint` (Verilator 5.020, `-Wall`, warnings are errors). Waivers go in `infra/lint/waivers.vlt`, one narrow line each, with a reason.
- Don't edit pages marked GENERATED; edit `infra/bundles.yaml` and run `make docs`.
