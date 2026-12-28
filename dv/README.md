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

dvsim is lowRISC's open-source simulation runner, built for OpenTitan. It doesn't simulate anything itself. It reads config files, builds each testbench with Xcelium, runs every test on its seeds in parallel, decides from each log whether the test passed, and prints a report.

**The config files** are hjson (JSON with comments, and quotes optional). Each one imports the one below it:

| File | What it sets |
|---|---|
| `boba_sim_cfgs.hjson` | Which testbenches the full regression includes |
| `<testbench>/<name>_sim_cfg.hjson` | One testbench: its DUT, top module, filelist, tests, regressions and seeds |
| `dvsim/common_sim_cfg.hjson` | Shared by all: where output goes, the pass and fail patterns, verbosity, and the waves, GUI and X-propagation modes |
| `dvsim/xcelium.hjson` | The `xrun` options for building and running |

A value in braces, like `{tb}` or `{svseed}`, is filled in from another key or from a command-line flag.

**One run, step by step:**

1. **Build:** compile and elaborate the testbench into a snapshot (`xrun -elaborate`).
2. **Run:** start each test from that snapshot (`xrun -r`), once per seed, each with a fresh random seed. Many tests run at once, up to `--max-parallel`.
3. **Decide:** a test passes only if its log has a `TEST PASSED` line and matches none of the fail patterns: `UVM_ERROR`, `UVM_FATAL`, `TEST FAILED`, or an Xcelium error or fatal (`*E` or `*F`, such as a failed assertion). `base_test` prints the `TEST PASSED` line.
4. **Report:** print a pass-rate table, then group failures into buckets by their first error line, with numbers masked, so 30 seeds hitting one bug show up as one bucket.

**Words dvsim uses:**

- **Test:** a name plus the UVM test class it runs (`uvm_test`).
- **Regression:** a named list of tests, run with `-i <name>`. A regression with no list, like `nightly`, runs every test in the testbench.
- **Reseed:** how many seeds each test gets.
- **Build mode:** a set of extra options that a flag such as `--waves` or `--gui` switches on.

**Flags worth knowing:**

| Flag | What it does |
|---|---|
| `-l` | List the tests and regressions in a config, and run nothing |
| `-i <test or regression>` | What to run |
| `--fixed-seed <seed>` | Run with one seed, such as a failure's |
| `--reseed N`, `-rx N` | Run each test on N seeds, or multiply every test's seed count by N |
| `--waves shm` | Dump waves. They're big, so use it for one test at a time |
| `--max-parallel N` | Run at most N tests at once. Keep N at or below the free Xcelium licenses; the default can be as high as 16, and extra jobs wait in the license queue |
| `--build-only`, `--run-only` | Only build, or rerun tests without rebuilding |
| `--run-timeout-mins N` | Kill any test that runs longer than N minutes |
| `--dry-run` | Print every command without running it |
| `--purge` | Clear old results for this testbench first |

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
