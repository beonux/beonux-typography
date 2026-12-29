#!/usr/bin/env python3
"""Make the small font files that a page loads first: Latin letters and signs, from Regular to Heavy.

uv run --no-project --with fonttools --with brotli python tools/small_fonts.py
The style sheet names the same characters and weights, and the full files cover all others."""

from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONTS = Path(__file__).resolve().parent.parent / "assets/_root/fonts"
NAMES = ["beonux-display", "beonux-sans", "beonux-sans-italic", "beonux-sans-caption", "beonux-sans-compact", "beonux-sans-mono"]
RANGES = [(0, 0xFF), (0x300, 0x36F), (0x2000, 0x206F)]
SIGNS = [0x152, 0x153, 0x178, 0x20AC, 0x2122, 0x2190, 0x2192, 0x2193, 0x2197, 0x2212, 0x2318, 0x2325, 0x1C5, 0x1E8A, 0x1E8B, 0x1E8C, 0x1E8D]


def characters():
    return [c for first, last in RANGES for c in range(first, last + 1)] + SIGNS


def small(path):
    font = TTFont(path, recalcTimestamp=False)
    options = subset.Options()
    options.layout_features = [*options.layout_features, "tnum"]
    cut = subset.Subsetter(options)
    cut.populate(unicodes=characters())
    cut.subset(font)
    if "fvar" in font:
        font = instantiateVariableFont(font, {"wght": (400, 800)})
    font.flavor = "woff2"
    font.save(path.with_name(f"{path.stem}-latin.woff2"))


def main():
    for name in NAMES:
        small(FONTS / f"{name}.woff2")


if __name__ == "__main__":
    main()
