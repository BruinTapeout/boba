# Getting Started

Welcome to **boba**, BruinTapeout's 2026–27 chip: an out-of-order RISC-V core with caches, a Wishbone SoC, peripherals and JTAG debug, fabricated on TSMC's 180nm process through Muse Semiconductor.

This site is where everyone starts. It will grow as the design does, with more detail and regression results as they come online.

## 1. Get Access

Ask a lead to add you to your team on GitHub: `boba-rtl`, `boba-dv` or `boba-pd`. Your team gives you write access to the [repository](https://github.com/BruinTapeout/boba).

## 2. Read the NDA Boundary

Before you write or paste anything, read the [NDA Boundary](nda.md). It takes two minutes and it's the one rule with no exceptions.

## 3. Get the Code

```sh
git clone https://github.com/BruinTapeout/boba.git
cd boba
```

The shared toolchain (`make lint`, `make test`) arrives before kickoff week. Until then, you only need Git.

## 4. Find Your Bundle

Every bundle has a page under [Bundle Specs](spec/index.md) with its scope, dependencies and interfaces. Your RTL goes in `rtl/<group>/<bundle>/`.

Your spec page is yours to fill in: the microarchitecture, ports, parameters and timing sections are blank until you write them.

## 5. Make a Change

1. Work on a branch, never directly on `main`.
2. Open a pull request whose title starts with your bundle ID, for example `MEM-3: add MMIO wait`.
3. Every pull request must build the docs and pass the NDA guard.
4. A lead approves every pull request. Changes under `rtl/` also need an approval from DV.
5. Pull requests are squash-merged, so your branch becomes one clean commit on `main`.

## Where Things Live

| Folder | What's in it |
|---|---|
| `rtl/<group>/<bundle>/` | RTL for one bundle |
| `dv/` | Testbenches and behavioral models |
| `sw/` | Startup code and test programs |
| `fpga/` | The FPGA prototype |
| `docs/` | This site |
| `infra/` | Scripts and configuration you rarely need to open |
