# Building inside TRX64U-MultiCore

This is a DFX (layer-2) core built by the host project, which is not part of this repository.
Use a checkout of https://github.com/Jondalar/TRX64U-MultiCore at the host version you target (the port was made on release 0.2.0), then:

1. Copy `cores/defender/`, `coreapp/cores/defender.cc`, `coreapp/cores/defender_regs.h` and `tests/coreapp/golden/menu_defender.txt` into it (same paths).
2. From the host checkout root run `python3 -I cores/defender/tools/register_defender.py` (idempotent; registers the core in the places outside
   `cores/defender`; what it does not script is listed in its docstring, e.g. the ROM-requirement table, logo, goldens).
3. Build with the host's normal core build (Vivado 2024.1): `build_core.sh defender`; out-of-context synth check: `cores/defender/synth_check.tcl`.
   Descriptor: `cores/defender/core.toml`.

The generated `layer2_defender.v` is made from the host's `cores/vc20/layer2_vc20.v` by `cores/defender/tools/gen_layer2_defender.py`; the generator needs the host checkout.

TODO(user): confirm the registration script still matches the host version you tag.
