#!/usr/bin/env python3
"""Turns the Defender of a TRX64U-MultiCore 0.3.3 tree (tag v0.3.3, 4bcf94c0; there a DFX core, T282) into the LARGE core of this overlay
(Jondalar/TRX64U-MultiCore#372: Defender goes back to its author as a large core in its own repository).
Run from the root of the tree the overlay was copied into:  python3 cores/defender/tools/register_defender.py
Idempotent: an edit already made is skipped; otherwise it must match exactly once (else the script stops naming the file and the text, and writes nothing).
Defender is already registered in v0.3.3 (check_core_id, romreq_table, logos, release notes, LICENSING, PROVENANCE, manual): those rows stay. Edits:
  1. remove cores/defender/core.toml and cores/defender/core_sources.tcl (the DFX descriptor and recipe; the overlay's cp -r cannot delete them):
     cores/defender/mono/core.toml is the core's only descriptor (delivery cfw, lane large-defender)
  2. host/layers.txt   ignore: cores/defender/sim -> cores/defender (a large core is in no layer key, as cores/pet)
  3. ci/sims.lane      the benches defender and defender_pins: core:defender -> large:defender
cores/defender/mono/host is made by tools/gen_mono.py (run it with --check after this script)."""
import os
import sys

ME = "register_defender"
PENDING = {}
REMOVE = []


def cur(path):
    if path in PENDING:
        return PENDING[path]
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def sub(path, old, new):
    t = cur(path)
    if new in t and old not in t:
        return
    if t.count(old) != 1:
        sys.exit("%s: %s: %r matched %d times (want 1)" % (ME, path, old, t.count(old)))
    PENDING[path] = t.replace(old, new)


if not os.path.isfile("tools/core_toml.py") or not os.path.isfile("host/layers.txt"):
    sys.exit("%s: run from the root of the TRX64U-MultiCore tree (v0.3.3)" % ME)
for p in ("cores/defender/mono/core.toml", "cores/defender/mono/build_mono.tcl", "cores/defender/mono/avid_pins.xdc", "cores/defender/mono/host/FROM",
          "cores/defender/app/sdk.toml", "cores/defender/layer2_defender.v"):
    if not os.path.isfile(p):
        sys.exit("%s: missing %s (overlay not copied in?)" % (ME, p))

for p in ("cores/defender/core.toml", "cores/defender/core_sources.tcl"):
    if os.path.exists(p):
        REMOVE.append(p)
sub("host/layers.txt", "\ncores/defender/sim\n", "\ncores/defender\n")
sub("ci/sims.lane", "\ndefender: core:defender\n", "\ndefender: large:defender\n")
sub("ci/sims.lane", "\ndefender_pins: core:defender\n", "\ndefender_pins: large:defender\n")

for p in REMOVE:
    os.remove(p)
for p in sorted(PENDING):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(PENDING[p])
done = REMOVE + sorted(PENDING)
print("changed:" if done else "no changes", *done, sep="\n  ")
