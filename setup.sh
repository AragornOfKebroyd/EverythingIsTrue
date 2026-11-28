#!/bin/bash
set -o pipefail


curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -- -y 
source $HOME/.elan/env
elan toolchain install leanprover/lean4:nightly-2026-07-27
elan default leanprover/lean4:nightly-2026-07-27
lean --version
