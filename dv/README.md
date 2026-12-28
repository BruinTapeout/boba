# DV

SystemVerilog/UVM testbenches, run with [dvsim](https://github.com/lowRISC/dvsim) on Cadence Xcelium on the UCLA server.

| Path | What's there |
|---|---|
| `dvsim/` | Shared simulation config: Xcelium flags, output layout, pass/fail patterns |
| `common/` | Code shared by every testbench, including the base test |
| `smoke/` | A tiny counter testbench that checks the flow itself, and the template for new ones |
| `models/` | Behavioral models of each interface (none yet) |
| `boba_sim_cfgs.hjson` | Every testbench in the nightly regression |

## How dvsim works

dvsim is lowRISC's open-source simulation runner, built for OpenTitan. It builds each testbench with Xcelium, runs its tests on random seeds in parallel, marks each one passed or failed from its log, and prints a report that groups failures with the same first error.

**The config files** are hjson (JSON with comments, and quotes optional). Each one imports the one below it:

| File | What it sets |
|---|---|
| `boba_sim_cfgs.hjson` | Which testbenches the full regression includes |
| `<testbench>/<name>_sim_cfg.hjson` | One testbench: its DUT, top module, filelist, tests, regressions and seeds |
| `dvsim/common_sim_cfg.hjson` | Shared by all: where output goes, the pass and fail patterns, verbosity, and the waves, GUI and X-propagation modes |
| `dvsim/xcelium.hjson` | The `xrun` options for building and running |

A value in braces, like `{tb}` or `{svseed}`, is filled in from another key or from a command-line flag.

**Words dvsim uses:**

- **Test:** a name plus the UVM test class it runs (`uvm_test`).
- **Regression:** a named list of tests, run with `-i <name>`. A regression with no list, like `nightly`, runs every test in the testbench.
- **Reseed:** how many seeds each test gets.

**Flags worth knowing:**

| Flag | What it does |
|---|---|
| `-l` | List the tests and regressions in a config, and run nothing |
| `-i <test or regression>` | What to run |
| `--fixed-seed <seed>` | Run with one seed, such as a failure's |
| `--reseed N` | Run each test on N seeds |
| `--waves shm` | Dump waves. They're big, so use it for one test at a time |
| `--max-parallel N` | Run at most N tests at once. Keep N at or below the free Xcelium licenses; the default can be as high as 16, and extra jobs wait in the license queue |

## Run a test

From the repo root on the server, once per shell (bash or zsh; if you're in tcsh, run `bash` first):

```sh
source setup.sh
```

The first time, this also installs dvsim into `.venv/`. Then:

```sh
dvsim dv/smoke/smoke_sim_cfg.hjson -i smoke_test                # one test
dvsim dv/smoke/smoke_sim_cfg.hjson -i smoke_test --waves shm    # with waves
dvsim dv/smoke/smoke_sim_cfg.hjson -i nightly                   # every test in a block
dvsim dv/boba_sim_cfgs.hjson -i nightly                         # every block
```

Results go to `scratch/<branch>/<dut>-sim-xcelium/`. Each test's log and waves are in `<n>.<test>/latest/`. Open waves with `verisium_debug`.

To rerun a failure, pass its seed: `-i <test> --fixed-seed <seed> --waves shm`. Waves are large, so leave them off for regressions. To keep results on another disk, set `SCRATCH_ROOT` before you source `setup.sh`.

## Add a testbench

1. Copy `dv/smoke/` and rename its files.
2. In the `_sim_cfg.hjson`, set the name, DUT, testbench top, filelist and tests.
3. Extend `base_test`. dvsim passes a test only if it prints `TEST PASSED` and logs no UVM errors; `base_test` prints that line.
4. Add the config to `use_cfgs` in `boba_sim_cfgs.hjson`.

Not set up yet: coverage (`--cov`) and publishing nightly results to the [Regressions](https://bruintapeout.github.io/boba/regressions/) page.
