# Defender (experimental port)

Williams Defender (1980) for TRX64U-MultiCore, a large core, ported by OldMan2525 (first as a DFX core, PR #210 and T282). The machine is Dar's from
MiSTer Arcade-Defender (`rtl/src`, changes and licence terms in `rtl/NOTICE`); the glue is ours (`rtl/trx`).

## State
- Simulated (GHDL, `sim/tb_def_core.vhd`): ROM download and read-back through the host's ROM aperture mapping, a 6809 test program
  from the reset vector, 60 Hz frames of 304 x 240 into a DDR2 model.
- Played on the C64U by its author at host 0.2.0 (PR #210). Built on this tree's host (0.3) in the matrix run 47075832494: WNS +0.075 ns, WHS +0.044 ns, no failing endpoint. The board (T282 S11) is open.

## ROM
`defender.rom`, 36,864 bytes, in `cores/defender/roms/` on the stick. Build it from your own MiSTer MRA and MAME set:

    python3 cores/defender/tools/make_defender_rom.py "Defender (Red Label).mra" defender.zip defender.rom

## Controls
SPACE / fire: fire. Joystick left/right: thrust that way (reverses first). `.` thrust, `,` reverse. A / Z or joystick up/down: up/down.
B smart bomb, H hyperspace, 1 / 2 start, 5 or F7 coin, F1 advance, F3 auto up, F5 high-score reset.

USB pads (two players; Map buttons, pad 1/2 in the menu remaps): A fire, B smart bomb, Y hyperspace, LB reverse, RB thrust,
Start = start 1, Back = coin, stick or D-pad to move (left/right thrust that way, reversing first). Reverse from a direction is
sent as repeated presses until the ship turns.

## Files
| Path | What |
|---|---|
| `rtl/src` | upstream, patched by `tools/patch_upstream.py` (exact-count edits) |
| `rtl/trx` | `def_core` (top), `def_glue` (6 MHz enables, window, inputs, audio, idle raster), `def_regs`, `def_pixw` |
| `layer2_defender.v` | generated from `cores/vc20/layer2_vc20.v` by `tools/gen_layer2_defender.py` |
| `mono/` | the large-core build: `core.toml`, `build_mono.tcl`, `build.sh`, `host/` (made by `tools/gen_mono.py`) |
| `synth_check.tcl` | the DFX core's standalone OOC check; does not run any more (its `core_sources.tcl` went with the DFX core) |
| `app/` | the core's own SDK app (T282): `sdk.toml`, `gateware.toml` (TOML A), `desc.toml`, `lib/defender.cc`, `tests/` |
