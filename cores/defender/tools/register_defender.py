#!/usr/bin/env python3
"""Registers the Defender core in a TRX64U-MultiCore 0.2.0 checkout (docs/dev/core-app-guide.md, 'Registering the core: the checklist').
Run from the repository root:  python3 -I cores/defender/tools/register_defender.py
Idempotent: an edit already present is skipped; every anchor must be found exactly once, otherwise the script stops and changes nothing.
Not done here (generated or for the maintainers): tests/coreapp/golden/* (UPDATE_GOLDEN=1 tests/coreapp/run.sh), host-app romreq_table.inc
(tests/coreapp/gen_romreq), tools/core_logos, tools/d24_ledger.txt (Alex)."""
import sys, re

edits = {}          # path -> text


def text(p):
    if p not in edits:
        edits[p] = open(p).read()
    return edits[p]


def after(p, anchor, new, present=None):
    """put `new` right after `anchor` (found exactly once) unless `present` (default: new) is already in the file"""
    t = text(p)
    if (present or new) in t:
        return
    n = t.count(anchor)
    if n != 1:
        sys.exit(f"register_defender: {p}: anchor found {n} times, expected 1:\n  {anchor!r}")
    edits[p] = t.replace(anchor, anchor + new)


def sub_lines(p, cond, old, new, expect):
    """in every line where cond(line) holds: replace `old` (once per line) by `new`; the number of lines changed must be `expect` (or 0 if done)"""
    lines = text(p).split("\n")
    done = sum(1 for l in lines if cond(l) and new in l)
    todo = [i for i, l in enumerate(lines) if cond(l) and new not in l]
    if done and not todo:
        return
    if done or len(todo) != expect:
        sys.exit(f"register_defender: {p}: {len(todo)} lines to change and {done} done, expected {expect}")
    for i in todo:
        if lines[i].count(old) != 1:
            sys.exit(f"register_defender: {p}:{i + 1}: {old!r} not there once")
        lines[i] = lines[i].replace(old, new)
    edits[p] = "\n".join(lines)


# ---- the application ------------------------------------------------------------------------------------------------------
after("coreapp/cores/cores.h", "extern const CoreDesc vc20_desc;\n", "extern const CoreDesc defender_desc;\n")
after("coreapp/src/table.cc", "    &neogeo_desc,\n", "    &defender_desc,\n")
after("host-app/target/u64ii/riscv/coreapp/Makefile", "\t\t\tvc20.cc \\\n", "\t\t\tdefender.cc \\\n")
for p in ("tools/build_coreapp.sh", "ci/trxapps.sh"):
    t = text(p)
    if not re.search(r'BLUEPRINT_CORES:-[^}"]*\bdefender\b', t):
        m = re.findall(r'(BLUEPRINT_CORES:-[^}]*?)(\}|")', t)
        if len(m) != 1:
            sys.exit(f"register_defender: {p}: BLUEPRINT_CORES default found {len(m)} times")
        edits[p] = t.replace(m[0][0] + m[0][1], m[0][0] + " defender" + m[0][1], 1)

# ---- the identity check: the pair and the plain VHDL form of def_regs.vhd's ID (id := x"4E464544";) -----------------------
after("tools/check_core_id.py",
      '         ("cores/ddt_novic/layer2_ddt_novic.v", "coreapp/cores/ddt_novic.cc"),\n',
      '         ("cores/defender/rtl/trx/def_regs.vhd", "coreapp/cores/defender.cc"),\n')
after("tools/check_core_id.py",
      "        m = re.search(r'else\\s+id\\s*:=\\s*x\"([0-9A-Fa-f]{8})\"\\s*;', text)\n",
      "    if not m:                                           # def_regs.vhd: the constant alone, id := x\"4E464544\";\n"
      "        m = re.search(r'\\bid\\s*:=\\s*x\"([0-9A-Fa-f]{8})\"\\s*;', text)\n")

# ---- tests --------------------------------------------------------------------------------------------------------------------
after("tests/coreapp/cores.txt", "vc20: vc20.cc vc20_regs.h\n", "defender: defender.cc defender_regs.h\n")
# every list in run.sh that links all the descriptors (they name amiga.cc and vc20.cc): defender.cc after vc20.cc
sub_lines("tests/coreapp/run.sh", lambda l: "amiga.cc" in l and " vc20.cc " in l, " vc20.cc ", " vc20.cc defender.cc ", 9)
after("tests/coreapp/test_desc.cc", "&neogeo_desc, &vc20_desc, ", "&defender_desc, ")
after("tests/coreapp/test_desc.cc", '    golden(&vc20_desc, "vc20");\n', '    golden(&defender_desc, "defender");\n')

# ---- the layers: the benches are no layer content ------------------------------------------------------------------------
after("host/layers.txt", "cores/apple2/sim\n", "cores/defender/sim\n")

# ---- documentation and release text ----------------------------------------------------------------------------------------
after("LICENSING.md",
      "| VIC-20 (VIC20Nano) | `cores/vc20/rtl` | GPL-3.0 as a repository; three files carry \"Replay hardware only\" headers; T65 BSD-style | see NOTICE |\n",
      "| Defender (Arcade-Defender_MiSTer, Dar) | `cores/defender/rtl` | CPUs and PIA (John E. Kent): GPL; Dar's machine files: \"educational use only\", "
      "no synthesized file with ROMs, no ROMs | see NOTICE; to be confirmed by the maintainers |\n")
t = text("PROVENANCE.md")
old = "(amiga, amiga1200, apple2, atari800, c264, cpc, neogeo, nes, snes, vc20, zx, zxnext)"
if "atari800, c264, cpc, defender," not in t:
    if t.count(old) != 1:
        sys.exit("register_defender: PROVENANCE.md: the NOTICE list not there once")
    edits["PROVENANCE.md"] = t.replace(old, "(amiga, amiga1200, apple2, atari800, c264, cpc, defender, neogeo, nes, snes, vc20, zx, zxnext)")
lines = text("PROVENANCE.md").split("\n")
if not any(l.startswith("| `defender`") for l in lines):
    idx = [i for i, l in enumerate(lines) if l.startswith("| `vc20` |")]
    if len(idx) != 1:
        sys.exit("register_defender: PROVENANCE.md: the vc20 table row not there once")
    lines.insert(idx[0] + 1, "| `defender` (Williams Defender, arcade) | Dar's Defender machine from MiSTer Arcade-Defender: `defender.vhd`, `williams_sound_board.vhd`; "
                 "`cpu09l_128a.vhd`, `cpu68.vhd`, `pia6821.vhd` (John E. Kent); `gen_ram.vhd` (Peter Wendrich); `dpram.vhd`, `CEGen.vhd` (MiSTer) | "
                 "https://github.com/MiSTer-devel/Arcade-Defender_MiSTer 041e62c | GPL (Kent); Dar: educational use only, no synthesized file with ROMs, no ROMs | "
                 "a clock enable on every process, read back of the download port, dpram as Vivado's template (cores/defender/rtl/NOTICE) | no ROM: `defender.rom` from the user's MRA and MAME set |")
    edits["PROVENANCE.md"] = "\n".join(lines)
after("PROVENANCE.md", "- **`vc20`**: the \"Replay hardware only\" headers of three files (MikeJ, Wolfgang Scherr); Gideon's VIA (GPL-3); T65\n  (BSD-style).\n",
      "- **`defender`**: John Kent's CPUs and PIA under the GPL; Dar's \"educational use only\" headers on the machine files (no redistribution of a\n"
      "  synthesized file with ROMs, none of the ROMs): the .cor carries no ROM, the maintainers to confirm that the terms fit the release.\n")
after("CORES.md", "| VIC-20 | VIC-20 (PAL) | Picture, sound, `.d64` on the 1541 with autostart | Start click stays | runs | n/a |\n",
      "| Defender | Williams Defender (arcade, 1980), Dar's MiSTer machine | Picture, sound, C64 keys and joystick (experimental, first port) | not yet run on the board | experimental | in progress |\n")
lines = text("docs/manual/12-roms.md").split("\n")
if not any(l.startswith("| Defender |") for l in lines):
    idx = [i for i, l in enumerate(lines) if l.startswith("| VIC-20 | `cores/vc20/roms/`")]
    if len(idx) != 1:
        sys.exit("register_defender: 12-roms.md: the VIC-20 row not there once")
    lines.insert(idx[0] + 1, "| Defender | `cores/defender/roms/` | `defender.rom` 36,864 (the MiSTer MRA image of Defender, Red Label: "
                 "`cores/defender/tools/make_defender_rom.py` builds it from your `.mra` and MAME `defender.zip`) | Yes |")
    edits["docs/manual/12-roms.md"] = "\n".join(lines)
after("tools/release_notes_mc.py", '         sources="coreapp/cores/vc20.cc (roms[], names and sizes); coreapp/cores/vc20_regs.h"),\n',
      '    dict(id="defender", match=("defender",), title="Defender", folder="defender",\n'
      '         files="`defender.rom` 36,864 bytes (the MRA image)", needed="yes",\n'
      '         sources="coreapp/cores/defender.cc (roms[], names and sizes); coreapp/cores/defender_regs.h"),\n')
after("tools/release_notes_mc.py", '    "vc20": "kernal.bin  basic.bin  char.bin",\n', '    "defender": "defender.rom",\n')

for p, t in edits.items():
    if t != open(p).read():
        open(p, "w").write(t)
        print("register_defender:", p)
print("register_defender: done")
