#!/bin/sh
# T282: the Defender core drives nothing on the slot or the IEC bus (tools/check_layer2_pins.py reads the wrapper and the decoupler list in the top.v of this core's own host copy: HOSTDIR; host/top.v has none since T284, without it the check reads 0 idle values).
set -e
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
HOSTDIR=cores/defender/mono/host python3 "$root/tools/check_layer2_pins.py" "$root/cores/defender/layer2_defender.v" layer2_defender def_core
echo "PASS pins defender"
