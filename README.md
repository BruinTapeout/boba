# boba

boba is BruinTapeout's 2026–27 chip: an out-of-order RISC-V core with caches, a Wishbone SoC, peripherals and JTAG debug, taped out on a TSMC 180nm shuttle through Muse Semiconductor (5 mm²).

- **Docs and spec:** https://bruintapeout.github.io/boba/ (built from `docs/`)
- **Plan:** [Boba bundle plan](https://claude.ai/artifact/XVeQNJck33KeozzkGMWfw8): bundles, schedule, interfaces, decisions
- **How we work:** [Boba execution plan](https://claude.ai/artifact/WH3tsUDUSgrBqhWVPBEv61): roles, weekly rhythm, infra

## Layout

| Folder | What lives there |
|---|---|
| `rtl/<group>/<bundle>/` | RTL for one bundle; its spec page is `docs/spec/<group>/<bundle>.md` |
| `dv/` | Testbenches, behavioral models, test lists |
| `sw/` | Startup code, linker scripts, test programs |
| `fpga/` | FPGA prototype: board wrapper, constraints, scripts |
| `flows/` | Lint, synthesis sanity and other open flows (never PDK data) |
| `docs/` | The spec: bundle pages, interfaces, decisions, process |
| `tools/` | Repo scripts: doc generator, NDA guard, GitHub setup |

## Rules that matter on day one

1. **NDA:** nothing derived from the TSMC PDK goes in this repo: no cell names, `.lib`, `.lef`, `.gds`, `.sdf`, SRAM datasheets or reports from the TSMC flow. CI blocks the obvious cases. See [docs/nda.md](docs/nda.md).
2. **Everything through a PR.** CI must be green; code owners and a DV reviewer approve RTL.
3. **Decisions live in [docs/decisions.md](docs/decisions.md).** If your change needs one that isn't made, open a Decision issue instead of guessing.

## Working on the docs

```sh
pip install -r requirements-docs.txt
make docs-serve        # http://127.0.0.1:8000
```

The toolchain image and `make lint` / `make test` arrive with IN-2 and IN-3 (by Jan 3).
