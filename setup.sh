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

command -v xrun >/dev/null || echo "WARNING: xrun not found, check 'module load xcelium'"
[ -x "$BOBA_ROOT/.venv/bin/dvsim" ] || echo "WARNING: dvsim install failed (needs Python 3.10+)"
