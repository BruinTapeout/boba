# Regression results

The [Regressions](https://bruintapeout.github.io/boba/regressions/) page shows nightly results from the UCLA server. Logs never leave the server: after each nightly run, the runner writes one summary file, and `publish.py` checks it and pushes it to a separate public repo, `BruinTapeout/boba-results`. The page reads that repo's GitHub Pages site.

## One-time setup

1. **Create the results repo** (a GitHub org admin): a public repo `BruinTapeout/boba-results` with a README. In its Settings → Pages, choose *Deploy from a branch*, branch `main`, folder `/ (root)`.
2. **Give the server a key for that repo only** (whoever runs the nightly on the server): make a new SSH key used only for this, and add its public half to `boba-results` under Settings → Deploy keys, with write access. The private half stays on the server and never goes in any repo.
3. **Clone `boba-results` on the server** with that key, next to the regression work.
4. **After each nightly,** the runner writes its summary file and runs:

   ```
   python3 infra/regress/publish.py run.json --results <path to the boba-results clone> --push
   ```

   Rerunning for the same run id replaces that run. A second run on one day uses an id like `2027-01-26.2`.

Until the first push, the page says there are no results yet. To see it with made-up data, open it with `?sample=1`.

## The run file

One JSON object per run:

```json
{
  "format": 1,
  "run": {"id": "2027-01-26", "kind": "nightly", "finished": "2027-01-26T03:12:00-08:00", "commit": "9c39961"},
  "bundles": {
    "uart": {
      "tests": [
        {"name": "reg_rw_test", "seed": 184467, "status": "pass", "seconds": 12.4},
        {"name": "rand_test_04", "seed": 99121, "status": "fail", "seconds": 40.1, "signature": "UVM_ERROR SCB mismatch"}
      ],
      "coverage": {"code": 71.2, "functional": 54.0}
    }
  }
}
```

| Field | What goes there |
|---|---|
| `run.id` | The night's date, `YYYY-MM-DD`, or `YYYY-MM-DD.N` for another run that day |
| `run.kind` | `nightly`, `manual` or `sample` |
| `run.finished` | When the run finished, as an ISO time with its offset |
| `run.commit` | The boba commit that was tested |
| `bundles` | One entry per bundle that ran, keyed by its slug from `infra/bundles.yaml` |
| `tests` | One entry per test run: `name`, `seed`, `status` (`pass`, `fail`, `timeout` or `error`), and optionally `seconds` and a one-line `signature` of the first error |
| `coverage` | Optional percentages from the simulator's coverage report: `code` and `functional` |

## What `publish.py` refuses or cleans

- **Refuses** any key not listed above, so nothing extra the runner adds by mistake (a log line, a path) gets published. It also refuses the whole file if any text matches `infra/nda_patterns.txt`.
- **Cleans** each `signature`: absolute paths become `<path>`, host names `<host>`, and license-server addresses `<license>`. Signatures are cut to 200 characters.
- **Warns** about bundle slugs that aren't in `infra/bundles.yaml`. The page lists those under Other.

## What gets written

In the `boba-results` clone:

- `runs/<id>.json`: the full, cleaned run, kept forever
- `latest.json`: the newest run
- `history.json`: counts and coverage per bundle for the last 120 runs, which the page's trends use

`python3 infra/regress/publish.py --check FILE...` checks files without writing anything. CI runs it on the page's sample data, in `docs/assets/regress-sample/`.
