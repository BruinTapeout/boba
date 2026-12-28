# Sets up a shell on the UCLA server for simulation (bash or zsh).
# Usage: source setup.sh
export BOBA_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
export SCRATCH_ROOT="${SCRATCH_ROOT:-$BOBA_ROOT/scratch}"
BOBA_DVSIM_VERSION=1.60.0

module load xcelium verisium

# First time only: install dvsim into the repo's .venv (needs Python 3.10+)
if [ ! -x "$BOBA_ROOT/.venv/bin/dvsim" ]; then
  python3 -m venv "$BOBA_ROOT/.venv" &&
    "$BOBA_ROOT/.venv/bin/pip" install -q "dvsim==$BOBA_DVSIM_VERSION"
fi

# Passed as a flag because dvsim 1.60.0 ignores the SCRATCH_ROOT variable
dvsim() {
  "$BOBA_ROOT/.venv/bin/dvsim" --proj-root "$BOBA_ROOT" --scratch-root "$SCRATCH_ROOT" "$@"
}

# Run one regression in every group that has testbenches, one group at a time:
#   dvsim_all smoke
#   dvsim_all nightly --max-parallel 4
dvsim_all() {
  if [ -z "$1" ]; then echo "usage: dvsim_all <smoke|nightly|test name> [dvsim flags]"; return 2; fi
  local reg="$1" rc=0 ran=0 cfg
  shift
  for cfg in "$BOBA_ROOT"/dv/*/*_sim_cfgs.hjson; do
    # Skip a group with no testbenches yet: its only config path is the shared one it imports.
    grep -E '"[^"]*_sim_cfg\.hjson"' "$cfg" | grep -v common_sim_cfg | grep -q . || continue
    echo "== $(basename "$(dirname "$cfg")"): $reg"
    dvsim "$cfg" -i "$reg" "$@" || rc=1
    ran=1
  done
  [ "$ran" = 1 ] || echo "No group has a testbench yet. Try: dvsim dv/example/example_sim_cfg.hjson -i smoke"
  return $rc
}

command -v xrun >/dev/null || echo "WARNING: xrun not found, check 'module load xcelium'"
[ -x "$BOBA_ROOT/.venv/bin/dvsim" ] || echo "WARNING: dvsim install failed (needs Python 3.10+)"
