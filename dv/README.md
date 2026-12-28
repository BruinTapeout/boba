# DV

SystemVerilog/UVM testbenches, run with [dvsim](https://github.com/lowRISC/dvsim) on Cadence Xcelium on the UCLA server.

| Path | What's there |
|---|---|
| `dvsim/` | Shared simulation config: Xcelium flags, output layout, pass/fail patterns |
| `common/` | Code shared by every testbench, including the base test |
| `smoke/` | A tiny counter testbench that checks the flow itself, and the template for new ones |
| `models/` | Behavioral models of each interface (none yet) |
| `boba_sim_cfgs.hjson` | Every testbench in the nightly regression |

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
