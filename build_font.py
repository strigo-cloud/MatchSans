"""Builds the Match Sans font families (4 styles each) from the Noto Sans
variable fonts by pinning the weight/width axes and baking in letter spacing.

Usage:
    python build_font.py [--src DIR]

The Noto Sans source directory (containing the two variable TTFs from
https://fonts.google.com/noto/specimen/Noto+Sans) is taken from, in order:
    1. the --src argument
    2. the NOTO_SANS_DIR environment variable
    3. ./Noto_Sans next to this script
"""
import argparse
import os
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).parent
DEFAULT_SRC = Path(os.environ.get("NOTO_SANS_DIR", ROOT / "Noto_Sans"))
OUT = ROOT / "MatchSans"
VERSION = "1.000"
UP = "NotoSans-VariableFont_wdth,wght.ttf"
IT = "NotoSans-Italic-VariableFont_wdth,wght.ttf"

# family name -> { style: (source file, wght, wdth, letter spacing in em, bold?, italic?) }
FAMILIES = {
    "Match Sans": {                                   # standard
        "Regular":     (UP, 400, 72.5,   0.00, False, False),
        "Bold":        (UP, 600, 64.7,   0.00, True,  False),
        "Italic":      (IT, 400, 81.3, 0, False, True),
        "Bold Italic": (IT, 600, 74.6,  0.00, True,  True),
    },
    "Match Sans Light": {                             # light variant
        "Regular":     (UP, 345, 70,   0.00, False, False),
        "Bold":        (UP, 480, 69.3, -0.015, True,  False),
        "Italic":      (IT, 345, 80,   0.00, False, True),
        "Bold Italic": (IT, 480, 78.4, -0.015, True,  True),
    },
}


def build(src_dir, family, style, src, wght, wdth, ls, bold, italic):
    ps_family = family.replace(" ", "")
    vf = TTFont(src_dir / src)
    font = instancer.instantiateVariableFont(vf, {"wght": wght, "wdth": wdth}, updateFontNames=False)
    upm = font["head"].unitsPerEm

    # Bake in the tracking (like CSS letter-spacing: extra space after every glyph)
    delta = round(ls * upm)
    if delta:
        hmtx = font["hmtx"].metrics
        for g, (adv, lsb) in hmtx.items():
            if adv > 0:                       # leave combining marks (zero width) alone
                hmtx[g] = (max(0, adv + delta), lsb)

    # Tables that only make sense in variable fonts
    for tag in ("STAT", "MVAR", "HVAR", "VVAR", "avar", "fvar", "gvar", "cvar"):
        if tag in font:
            del font[tag]

    # Style linking: Regular/Bold/Italic/Bold Italic = one family (RIBBI)
    os2, head = font["OS/2"], font["head"]
    os2.usWeightClass = 700 if bold else 400
    os2.usWidthClass = 5
    sel = os2.fsSelection & ~(1 | 32 | 64 | 256 | 512)   # clear italic, bold, regular, WWS, oblique
    if italic: sel |= 1
    if bold:   sel |= 32
    if not (bold or italic): sel |= 64
    os2.fsSelection = sel
    head.macStyle = (1 if bold else 0) | (2 if italic else 0)
    font["post"].italicAngle = font["post"].italicAngle if italic else 0

    # Names (copyright and license records of Noto Sans are kept unchanged)
    ps_style = style.replace(" ", "")
    name = font["name"]
    for nid in (1, 2, 3, 4, 5, 6, 16, 17, 21, 22, 25):
        name.removeNames(nameID=nid)
    vals = {
        1: family,
        2: style,
        3: f"{VERSION};{ps_family}-{ps_style}",
        4: f"{family} {style}",
        5: f"Version {VERSION}; derived from Noto Sans (wght {wght}, wdth {wdth}, ls {ls}em)",
        6: f"{ps_family}-{ps_style}",
    }
    for nid, s in vals.items():
        name.setName(s, nid, 3, 1, 0x409)     # Windows
        name.setName(s, nid, 1, 0, 0)         # Mac
    head.fontRevision = float(VERSION)

    OUT.mkdir(exist_ok=True)
    path = OUT / f"{ps_family}-{ps_style}.ttf"
    font.save(path)
    print(f"{path.name:28} wght {wght:4}  wdth {wdth:5}  ls {ls:+.3f}em ({delta:+d} units)")


def main():
    parser = argparse.ArgumentParser(description="Build the Match Sans fonts from Noto Sans.")
    parser.add_argument("--src", type=Path, default=DEFAULT_SRC,
                        help="directory with the Noto Sans variable fonts "
                             "(default: $NOTO_SANS_DIR or ./Noto_Sans)")
    src_dir = parser.parse_args().src

    missing = [f for f in (UP, IT) if not (src_dir / f).is_file()]
    if missing:
        parser.error(f"Noto Sans source files not found in {src_dir}: {', '.join(missing)}\n"
                     "Download Noto Sans from https://fonts.google.com/noto/specimen/Noto+Sans "
                     "and pass its directory via --src or NOTO_SANS_DIR.")

    for family, styles in FAMILIES.items():
        for style, args in styles.items():
            build(src_dir, family, style, *args)
    print("->", OUT)


if __name__ == "__main__":
    main()
