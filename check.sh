#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
"${LEAN:-lean}" -t 0 -DwarningAsError=true ConcaveMinimax.lean
python3 verify.py
