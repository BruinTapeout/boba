# boba

boba is BruinTapeout's 2026–27 chip: an out-of-order RISC-V core with caches, a Wishbone SoC, peripherals and JTAG debug, taped out on a TSMC 180nm shuttle through Muse Semiconductor (5 mm²).

- **Docs and spec:** https://bruintapeout.github.io/boba/ (built from `docs/`)

## Layout

| Folder | What lives there |
|---|---|
| `rtl/<group>/<bundle>/` | RTL for one bundle; its spec page is `docs/spec/<group>/<bundle>.md` |
| `dv/` | Testbenches, behavioral models, test lists |
| `sw/` | Startup code, linker scripts, test programs |
| `fpga/` | FPGA prototype: board wrapper, constraints, scripts |
| `docs/` | The docs site: getting started, NDA boundary, bundle specs |
| `infra/` | Plumbing you rarely open: bundle data (`bundles.yaml`), scripts, docs config |

## Rules that matter on day one

1. **NDA:** nothing derived from the TSMC PDK goes in this repo: no cell names, `.lib`, `.lef`, `.gds`, `.sdf`, SRAM datasheets or reports from the TSMC flow. CI blocks the obvious cases. See [docs/nda.md](docs/nda.md).
2. **Everything through a PR.** CI must be green; a lead approves every PR, and DV also approves RTL.
3. **Don't guess at architecture.** If your change needs a decision that hasn't been made, open a Decision issue and ask the chip lead.

## Working on the docs

```sh
pip install -r infra/requirements-docs.txt
make docs-serve        # http://127.0.0.1:8000
```

To check RTL before you push, install Verilator 5.020 and run `make lint`; CI runs the same check.
