#!/bin/bash
set -euo pipefail

VERSION="nightly-2026-07-27"
TOOLCHAIN="leanprover/lean4:$VERSION"

if ! command -v curl &> /dev/null; then
    echo "Installing curl..."
    sudo apt update
    sudo apt install -y curl
fi

if ! command -v elan &> /dev/null; then
    echo "Installing Elan..."
    curl -sSf https://elan.lean-lang.org/elan-init.sh | sh -s -- -y
fi

source "$HOME/.elan/env"

# install correct lean version
if ! elan toolchain list | grep "$VERSION"; then
    echo "Installing Lean toolchain: $TOOLCHAIN"
    elan toolchain install "$TOOLCHAIN"
fi

# set default lean version
echo "$TOOLCHAIN" > lean-toolchain

# check version
lean --version