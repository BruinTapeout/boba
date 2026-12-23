# RTL

One folder per group, one folder per bundle inside it. Each group folder's README lists its bundles and links their spec pages.

## Bundle conventions

Every bundle folder needs three things, and `make lint` checks all of them:

1. **One module per file, named after the file.** `dcache_tags.sv` holds `module dcache_tags`.
2. **A top module named after the folder.** `rtl/memory/dcache/` has `module dcache`.
3. **A filelist named after the folder** listing the bundle's sources in compile order, packages first, with paths from the repo root:

```text
// rtl/memory/dcache/dcache.f
rtl/memory/dcache/dcache_pkg.sv
rtl/memory/dcache/dcache_tags.sv
rtl/memory/dcache/dcache.sv
```

A filelist can use `+incdir+`, `+define+`, and `-f` to pull in another filelist. Shared packages live in `rtl/common/`, listed in `rtl/common/common.f`, and every bundle gets them automatically.

Lint and the Xcelium sims on the server read the same filelists, so they always compile the same sources. A file that isn't in a filelist fails lint.
