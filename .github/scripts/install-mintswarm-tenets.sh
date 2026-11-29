#!/usr/bin/env bash
# Installs mintswarm-tenets built from mintswarm commit REV into DIR/bin.
#
#   install-mintswarm-tenets.sh REV DIR
#
# cargo install doesn't read the source's rust-toolchain.toml, so this takes the toolchain
# mintswarm pins at that commit rather than whatever the runner defaults to.
set -euo pipefail
rev="$1"
dir="$2"
channel="$(curl -fsSL "https://raw.githubusercontent.com/mintswarm/mintswarm/$rev/rust-toolchain.toml" \
  | sed -n 's/^channel *= *"\(.*\)"$/\1/p')"
test -n "$channel"
rustup toolchain install "$channel" --profile minimal
cargo "+$channel" install --quiet --locked \
  --git https://github.com/mintswarm/mintswarm --rev "$rev" \
  --root "$dir" mintswarm-tenets
