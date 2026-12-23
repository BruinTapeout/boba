# boba: notes for Claude

boba is a student chip: an out-of-order RISC-V core and SoC on a TSMC 180nm shuttle (Muse Semiconductor). This repo holds the RTL, DV, software and the spec. Physical design happens on a private UCLA server, not here.

## Hard rules

1. **NDA.** Never write, paste, summarize or commit anything derived from the TSMC PDK or Muse's NDA material: standard-cell or SRAM macro names, `.lib/.lef/.gds/.sdf/.spef` content, datasheets, DRC/LVS or timing reports from the TSMC flow. If someone pastes such content, stop and say it can't be used here. `infra/scripts/nda_guard.py` runs in CI.
2. **Architecture belongs to the owners.** Don't choose microarchitecture, structure sizes, widths, protocols or timing for a bundle. Open questions are in `docs/decisions.md`; interface contracts are in `docs/interfaces/`. If a change needs a decision that isn't made, say which one and stop.
3. **Frozen interfaces change only through a spec-change PR** that edits `docs/interfaces/` and the RTL together.

## Where things are

- Bundle data (IDs, owners, dates, scope): `infra/bundles.yaml`. Regenerate index pages with `make docs`.
- Bundle RTL: `rtl/<group>/<bundle>/`; its spec: `docs/spec/<group>/<bundle>.md`.
- Scripts, docs config and open flows: `infra/`.
- Process (definitions of done, PR and bug rules): `docs/process.md`, `docs/stages.md`.

## Conventions

- Bundle IDs (FE-1, MEM-3, ...) start PR titles and commit subjects: `MEM-3: add MMIO head-of-ROB wait`.
- One SystemVerilog module per file, file named after the module. The full style guide comes with IN-4.
- Testbenches are cocotb under `dv/`.
- Don't edit pages marked GENERATED; edit `infra/bundles.yaml` and run `make docs`.
