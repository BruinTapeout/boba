# Copyright lowRISC contributors (OpenTitan project).
# Licensed under the Apache License, Version 2.0, see LICENSE in this folder for details.
# SPDX-License-Identifier: Apache-2.0
# Modified for boba.

# Called by dvsim, which passes these variables in.
export SHELL := /usr/bin/env bash
.PHONY: build run

build:
	mkdir -p ${build_dir}
	cd ${build_dir} && ${build_cmd} ${build_opts}

run:
	mkdir -p ${run_dir}
	cd ${run_dir} && ${run_cmd} ${run_opts}
