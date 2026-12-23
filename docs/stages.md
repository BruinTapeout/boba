# Stages

Every bundle moves through three checkpoints. A checkpoint is met when the evidence below exists, not when someone says it's close.

## Stub (Jan 25; PLAT-1's model Jan 11)

- [ ] Bundle folder created by the owner's first PR
- [ ] Ports match the interface pages it produces and consumes
- [ ] Merged into the core or SoC skeleton
- [ ] Lint clean; smoke test green in CI
- [ ] Spec page has microarchitecture and ports filled in

## Stage 1 (the bundle's due date, Mar 5 for most)

- [ ] Stage 1 scope from the spec page implemented and merged
- [ ] Testplan written by the DV owner; its directed tests pass in the nightly
- [ ] Any chicken bit the bundle has is tested both on and off
- [ ] DV owner signs off on the tracking issue

## Gate (Apr 23)

- [ ] ISS comparison clean on random seeds and architecture tests passing for a week (core bundles)
- [ ] No open P0 bugs against the bundle
- [ ] Optional bundles: enable bit defaults off, PD has signed off on area, chip lead says go
