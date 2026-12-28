#!/usr/bin/env python3
"""Registers the Defender (a large core, overlay layout) in a TRX64U-MultiCore 0.3.10 tree (tag v0.3.10, 2395b4d8).
Run from the root of the tree the overlay was copied into:  python3 cores/defender/tools/register_defender.py
One edit: host/layers.txt, section ignore: gets the line cores/defender (every tracked file of cores/ is in exactly one section, ci/layers_check.sh; a large
core is in no layer key). Everything else MultiCore needs it finds by itself: mono/core.toml (lane large-defender), app/sdk.toml, app/tests/units.sh.
Idempotent: a second run says "no changes"; an anchor that does not match exactly once stops the script and nothing is written.
The 0.3.3 form of this script (it turned that release's DFX Defender into the large core) is at the tag v0.3.3 of defender-trx64u."""
import os
import sys

ME = "register_defender"
LAYERS, LINE, ANCHOR = "host/layers.txt", "cores/defender", "\ncores/diag\n"

if not os.path.isfile("tools/core_toml.py") or not os.path.isfile(LAYERS):
    sys.exit("%s: run from the root of the TRX64U-MultiCore tree (v0.3.10)" % ME)
if os.path.isdir("cores/pet") or os.path.exists("cores/defender/core.toml"):
    sys.exit("%s: this tree has cores/pet or cores/defender/core.toml: it is a MultiCore before 0.3.8" % ME)
for p in ("cores/defender/mono/core.toml", "cores/defender/mono/build_mono.tcl", "cores/defender/mono/avid_pins.xdc", "cores/defender/mono/host/FROM",
          "cores/defender/app/sdk.toml", "cores/defender/layer2_defender.v"):
    if not os.path.isfile(p):
        sys.exit("%s: missing %s (overlay not copied in?)" % (ME, p))

with open(LAYERS, encoding="utf-8", newline="") as f:
    t = f.read()
if LINE in t.split("\n"):
    print("no changes")
    sys.exit(0)
if t.count(ANCHOR) != 1:
    sys.exit("%s: %s: %r matched %d times (want 1)" % (ME, LAYERS, ANCHOR, t.count(ANCHOR)))
with open(LAYERS, "w", encoding="utf-8", newline="") as f:
    f.write(t.replace(ANCHOR, ANCHOR + LINE + "\n"))
print("changed: " + LAYERS)
