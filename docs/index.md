---
hide:
  - toc
---

<div class="boba-hero" markdown>

# boba

<p class="lede">An out-of-order RISC-V core with caches, a Wishbone SoC, peripherals and JTAG debug, built by BruinTapeout on TSMC 180nm through Muse Semiconductor.</p>

<div class="boba-stats">
<div><b>180nm</b><span>TSMC process</span></div>
<div><b>5 mm²</b><span>Die area</span></div>
<div><b>22</b><span>Bundles</span></div>
<div><b>Jun 4</b><span>GDS due</span></div>
</div>

[Start Here](#start-here){ .md-button .md-button--primary } [NDA Boundary](nda.md){ .md-button }

</div>

## Start Here

<div class="boba-steps" markdown>

<div class="boba-step" markdown>
<span class="n">1</span>

### Get Access

Ask a lead to add you to your GitHub team: `boba-rtl`, `boba-dv` or `boba-pd`. Your team gives you write access to the [repository](https://github.com/BruinTapeout/boba).
</div>

<div class="boba-step" markdown>
<span class="n">2</span>

### Read the NDA Boundary

Before you write or paste anything, read the [NDA Boundary](nda.md). It's short, and it's the one rule with no exceptions.
</div>

<div class="boba-step" markdown>
<span class="n">3</span>

### Get the Code

```sh
git clone https://github.com/BruinTapeout/boba.git
```

To check RTL before you push, install Verilator 5.020 and run `make lint`. CI runs the same check on every pull request.
</div>

<div class="boba-step" markdown>
<span class="n">4</span>

### Find Your Bundle

Your bundle has a page under [Bundle Specs](spec/index.md) with its scope and dependencies, and its RTL lives in `rtl/<group>/<bundle>/`. The design sections of the page are yours to write.
</div>

<div class="boba-step" markdown>
<span class="n">5</span>

### Make a Change

Work on a branch and open a pull request titled with your bundle's folder, like `dcache: add refill FSM`. CI lints your RTL, builds the docs and runs the NDA guard. A lead approves every pull request, DV also approves anything under `rtl/`, and it's squash-merged into `main`.
</div>

</div>

## Where Things Live

| Folder | What's in it |
|---|---|
| `rtl/<group>/<bundle>/` | RTL for one bundle |
| `dv/` | Testbenches and behavioral models |
| `sw/` | Startup code and test programs |
| `fpga/` | The FPGA prototype |
| `docs/` | This site |
| `infra/` | Scripts and configuration you rarely need to open |
