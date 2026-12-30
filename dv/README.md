# DV

SystemVerilog/UVM testbenches, run with [dvsim](https://github.com/lowRISC/dvsim) on Cadence Xcelium on the UCLA server.

| Path | What's there |
|---|---|
| `frontend/`, `backend/`, `memory/`, `soc/`, `optional/` | One folder per group, like `rtl/`. Each bundle's testbench goes in `<group>/<bundle>/`, and each group lists its testbenches in `<group>_sim_cfgs.hjson` |
| `example/` | A small counter testbench that shows how one is built. Copy it to start yours. The counter isn't part of the chip |
| `common/` | Code shared by every testbench, including the base test |
| `dvsim/` | Shared simulation config: Xcelium flags, output layout, pass/fail patterns, and the smoke and nightly regressions |
| `models/` | Behavioral models of each interface (none yet) |

## Smoke and nightly

Every testbench has two regressions:

- **smoke:** a few quick tests, one seed each, for checking a change before you push it. Each testbench lists its own.
- **nightly:** every test in the testbench, each on as many seeds as it asks for.

Each test runs one sequence, so a regression is really a list of sequences.

## Run tests

From the repo root on the server, once per shell (bash or zsh; if you're in tcsh, run `bash` first):

```sh
source setup.sh
```

The first time, this also installs dvsim into `.venv/`, using `python3.12` (the server's default `python3` is too old). To use another Python 3.10+, set `BOBA_PYTHON` first. Then:

```sh
dvsim_all smoke                                        # smoke in every group
dvsim_all nightly                                      # nightly in every group
dvsim dv/frontend/frontend_sim_cfgs.hjson -i smoke     # one group
dvsim dv/frontend/decode/decode_sim_cfg.hjson -i nightly     # one testbench
dvsim dv/frontend/decode/decode_sim_cfg.hjson -i <test>      # one test
dvsim dv/example/example_sim_cfg.hjson -i smoke        # the example
```

`dvsim_all` runs one group at a time, skips groups with no testbenches yet, and passes any extra flags on to dvsim.

Results go to `scratch/<branch>/<dut>-sim-xcelium/`. Each test's log and waves are in `<n>.<test>/latest/`. Every run empties the testbench folders it uses before it starts, so they only ever hold the latest run; `--run-only` (`-ru`) keeps the folder and reuses its build. Open waves with `verisium_debug`. To keep results on another disk, set `SCRATCH_ROOT` before you source `setup.sh`.

To rerun a failure, pass its seed: `-i <test> --fixed-seed <seed> --waves shm`. Waves are large, so leave them off for regressions.

### status.json

While a run goes, `dvsim` keeps `status.json` up to date in the testbench folder, next to dvsim's `passed/`, `failed/`, `killed/` and `running/` folders (each holds a link to the run folder of every test in that state). It's written when the run starts and again every time a test changes state:

```json
{
  "summary": { "total": 23, "queued": 0, "dispatched": 23, "running": 0,
               "passed": 21, "failed": 1, "killed": 1 },
  "builds": { "default": { "status": "passed" } },
  "passed": ["0.random_test", "1.random_test", "0.reset_test"],
  "failed": [{ "test": "0.count_test", "seed": 943482356, "log": "0.count_test/latest/run.log",
               "line": 8, "error": "UVM_ERROR ... q mismatch: expected 8'h03, got 8'h04" }],
  "killed": [{ "test": "0.wrap_test", "seed": 3032442591, "log": "0.wrap_test/latest/run.log",
               "reason": "timeout" }]
}
```

- **summary:** `queued` tests are waiting to start, `dispatched` ones have started (including the ones `running`), and the rest of the counts are tests that finished.
- **failed:** `error` is the line dvsim failed the test on, `line` is where it is in `log`, and `seed` is the one to rerun with.
- **killed:** `reason` is `timeout` (ran past its time limit), `stopped` (you stopped the run) or `build failed`, in which case the build's error is under `builds`.

`infra/regress/dvsim_status.py` does this by hooking into dvsim, so it only works on the dvsim version `setup.sh` installs. On any other version, dvsim still runs but prints that `status.json` isn't written.

## How dvsim works

dvsim is lowRISC's open-source simulation runner, built for OpenTitan. It builds each testbench with Xcelium, runs its tests on random seeds in parallel, marks each one passed or failed from its log, and prints a report that groups failures with the same first error.

**The config files** are hjson: JSON with comments, where quotes are optional for a value alone on its line. Inside `{ }` on one line, quote every text value, because an unquoted one runs to the end of the line. Each file imports the one below it:

| File | What it sets |
|---|---|
| `<group>/<group>_sim_cfgs.hjson` | Which testbenches the group has |
| `<group>/<bundle>/<bundle>_sim_cfg.hjson` | One testbench: its DUT, top module, filelist, tests and smoke list |
| `dvsim/common_sim_cfg.hjson` | Shared by all: where output goes, the pass and fail patterns, verbosity, the smoke and nightly regressions, and the waves, GUI and X-propagation modes |
| `dvsim/xcelium.hjson` | The `xrun` options for building and running |

A value in braces, like `{tb}` or `{svseed}`, is filled in from another key or from a command-line flag.

**Words dvsim uses:**

- **Test:** a name, the UVM test class it runs (`uvm_test`) and the sequence that class starts (`uvm_test_seq`).
- **Regression:** a named list of tests, run with `-i <name>`.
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

## Add a testbench

1. Copy `dv/example/` to `dv/<group>/<bundle>/` and rename its files and classes.
2. In the `_sim_cfg.hjson`, set the name, DUT, testbench top and filelist.
3. Write one sequence per thing to test, and add a test for each: its name and its `uvm_test_seq`. Give random tests more seeds with `reseed`.
4. List your quick tests in the `smoke` regression. `nightly` needs no list.
5. Add the config's path to `use_cfgs` in `<group>/<group>_sim_cfgs.hjson`.

Your base test extends `base_test` from `dv/common/`. It starts the sequence a test names with `create_test_seq()`, as `example_base_test` does. `base_test` also prints the `TEST PASSED` line that dvsim needs; a test passes only with that line and no UVM errors or Xcelium errors.

Not set up yet: coverage (`--cov`) and publishing results to the [Regressions](https://bruintapeout.github.io/boba/regressions/) page.
