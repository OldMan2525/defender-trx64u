# Williams Defender for TRX64U-MultiCore

Williams Defender (1980) core for the "TRX64U-MultiCore" host by Alex Damhuis (Jondalar), ported from Dar's (darfpga)
[Arcade-Defender_MiSTer](https://github.com/MiSTer-devel/Arcade-Defender_MiSTer) (commit 041e62c). Core notes: [`cores/defender/README.md`](cores/defender/README.md).

**Status: experimental.** Simulated with GHDL only; not yet synthesized in Vivado or run on a C64 Ultimate (TODO(user): update after the first hardware test).

This core is for non-commercial use, under the terms of Dar (darfpga) quoted in DAR-NOTICE.

## ROM (not included)
No ROM is in this repository or in the `.cor`. You supply `defender.rom` (36,864 bytes) yourself, built from your own MiSTer MRA and MAME ROM set:

    python3 cores/defender/tools/make_defender_rom.py "Defender (Red Label).mra" defender.zip defender.rom

Place it in the core's ROM folder on the stick (TODO(user): confirm the exact folder, presumably `cores/defender/roms/`).

## Install
Download `defender.cor` from the Releases page once there is one, and copy it to the stick as the host instructs (TODO(user): confirm the folder and install steps).

## Build
Layer-2 (DFX) core built inside the host project, see [`docs/host-integration.md`](docs/host-integration.md). No host files are copied here except those listed
in [PROVENANCE.md](PROVENANCE.md). TODO(user): confirm the build steps and host version to tag.

## No ROMs in the tree
`tools/check_no_roms.sh` checks that no ROM content is tracked (run it before every release and on every `.cor`). It passes on this tree.

## Licence and provenance
- Our glue and the files adapted from the host's `vc20` core: GPL-3.0-or-later ([LICENSE](LICENSE)).
- Dar's machine files: the terms in [DAR-NOTICE](DAR-NOTICE), word for word from his file headers.
- John E. Kent's CPU and PIA files: GNU GPL, as in their headers. Peter Wendrich's RAM files and MiSTer's CEGen keep their own notices.
- Upstream URL, commit, per-file header terms, our changes and sha256 of the pristine files: [PROVENANCE.md](PROVENANCE.md) and `cores/defender/rtl/NOTICE`.
- TODO(user): ask Alex for the one-line permission covering the host files under Dar's terms (GPL-3 files mixed with Dar's educational-only files).

Rights holders who see a problem with any part listed here: please contact us, and we remove the part concerned.
