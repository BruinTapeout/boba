# Sets up a shell on the UCLA server for simulation (bash or zsh).
# Usage: source setup.sh
export BOBA_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
export SCRATCH_ROOT="${SCRATCH_ROOT:-$BOBA_ROOT/scratch}"
BOBA_DVSIM_VERSION=1.60.0
# dvsim needs Python 3.10+; the server's default python3 is 3.6. Override with BOBA_PYTHON.
BOBA_PYTHON="${BOBA_PYTHON:-python3.12}"

module load xcelium verisium

# First time only: install dvsim into the repo's .venv. --clear replaces a .venv left
# half-made by an earlier failed attempt.
if [ ! -x "$BOBA_ROOT/.venv/bin/dvsim" ]; then
  if ! "$BOBA_PYTHON" -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; then
    echo "ERROR: dvsim needs Python 3.10+, and '$BOBA_PYTHON' isn't. Set BOBA_PYTHON to one that is."
  else
    "$BOBA_PYTHON" -m venv --clear "$BOBA_ROOT/.venv" &&
      "$BOBA_ROOT/.venv/bin/pip" install -q "dvsim==$BOBA_DVSIM_VERSION"
  fi
fi

# Runs dvsim through infra/regress/dvsim_status.py, which keeps status.json up to date in each
# testbench folder during the run. The roots are flags because dvsim 1.60.0 ignores SCRATCH_ROOT.
# Each run empties the testbench folders it uses first (dvsim's --purge), so they hold only the
# latest run. Not with flags that need what's there: --run-only reuses the build, a dry run
# shouldn't delete anything, and the coverage flags read earlier results.
dvsim() {
  local purge=--purge arg
  for arg in "$@"; do
    case "$arg" in
      -ru | --run-only | -n | --dry-run | --cov-merge-previous | --cov-unr | --cov-analyze) purge= ;;
    esac
  done
  "$BOBA_ROOT/.venv/bin/python" "$BOBA_ROOT/infra/regress/dvsim_status.py" \
    --proj-root "$BOBA_ROOT" --scratch-root "$SCRATCH_ROOT" $purge "$@"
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
[ -x "$BOBA_ROOT/.venv/bin/dvsim" ] || echo "WARNING: dvsim isn't installed; see the message above"
