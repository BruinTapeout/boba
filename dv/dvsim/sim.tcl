# Copyright lowRISC contributors (OpenTitan project).
# Licensed under the Apache License, Version 2.0, see LICENSE in this folder for details.
# SPDX-License-Identifier: Apache-2.0
# Modified for boba.

# Run by xrun at time 0.
if {$::env(WAVES) eq "shm"} {
  database -open waves.shm -default -shm
  probe $::env(TB_TOP) -all -depth all -memories -shm
}
if {$::env(GUI) ne "1" && $::env(GUI) ne "True"} {
  run
  finish 2
}
