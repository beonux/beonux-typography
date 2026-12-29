#!/usr/bin/env python3
"""Write the sizes, spaces and colours of the site as Lean facts, which proofs/ then holds against the rules.

    python3 tools/facts.py            # write proofs/BeonuxTypographyProofs/Facts.lean
    python3 tools/facts.py --check    # fail if that file no longer matches the site
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "proofs/BeonuxTypographyProofs/Facts.lean"
LANGUAGES = ("en", "fr")
TEXT, SIGN = 70, 30
# Letters or a sign, what lies behind it, and the least contrast in tenths.
PAIRS = [
    *((ink, back, TEXT) for ink in ("ink", "ink-soft", "ink-muted") for back in ("bg", "picture", "surface", "surface-soft")),
    *((ink, back, TEXT) for ink in ("accent", "accent-hover") for back in ("bg", "picture", "surface")),
    ("accent-ink", "accent", TEXT),
    ("on-accent-soft", "accent-soft", TEXT),
    ("warn-ink", "warn-soft", TEXT),
    *((f"hl-{name}", "code-bg", TEXT) for name in ("comment", "string", "constant", "keyword", "entity", "variable")),
    *((mark, back, SIGN) for mark in ("line", "focus") for back in ("bg", "picture", "surface")),
]


def colours(css, opening):
    """The six-digit colours of the first block that starts with `opening`."""
    block = css.split(opening, 1)[1].split("}", 1)[0]
    return dict(re.findall(r"--([\w-]+): #([0-9a-f]{6});", block))


def picture(css, palette):
    """The page colour where the picture over it is worst: all black on a light page, all white on a dark one."""
    veil = int(re.search(r"--beonux-wall\);[^}]*?opacity: 0\.(\d\d);", css)[1])
    page = [int(palette["bg"][i : i + 2], 16) for i in (0, 2, 4)]
    if sum(page) > 384:
        worst = [c * (100 - veil) // 100 for c in page]
    else:
        worst = [-(-(c * (100 - veil) + 255 * veil) // 100) for c in page]
    return palette | {"picture": bytes(worst).hex()}


def linear(channel):
    """The light of one channel in millionths, rounded down. Lean checks every value of this table."""
    if channel <= 10:
        return channel * 10**8 // 329460
    goal, size = (1000 * channel + 14025) ** 12 * 10**30, 269025**12
    low, high = 0, 10**6
    while low < high:
        middle = (low + high + 1) // 2
        low, high = (middle, high) if middle**5 * size <= goal else (low, middle - 1)
    return low


def sizes(lang):
    page = (ROOT / f"pages/{lang}/text-styles.md").read_text(encoding="utf-8")
    return [int(n) for n in re.findall(r"^\| [^|]+ \| (\d+) px \|", page, re.M)]


def chains(lang):
    page = (ROOT / f"pages/{lang}/golden-ratio.md").read_text(encoding="utf-8")
    return [[int(n) for n in line.split(", ")] for line in re.findall(r"^- ([\d, ]+)$", page, re.M)]


def same(name, values):
    """One value for all, or an error that says what differs."""
    if any(value != values[0] for value in values):
        sys.exit(f"{name}: these should be the same: {values}")
    return values[0]


def pair(palette, ink, back, need):
    channels = ", ".join(str(int(palette[name][i : i + 2], 16)) for name in (ink, back) for i in (0, 2, 4))
    return f"  ({channels}, {need}) -- {ink} on {back}"


def lean(name, kind, rows):
    """A Lean list with one row on each line. The comma goes before the row, so that a row can end in a comment."""
    return f"def {name} : List {kind} := [\n" + "\n".join(("  " if not i else ", ") + r.strip() for i, r in enumerate(rows)) + "\n]\n"


def facts():
    css = (ROOT / "_layouts/styles.css").read_text(encoding="utf-8")
    light = picture(css, colours(css, ':root[data-theme="light"] {'))
    dark = picture(css, same("dark colours", [colours(css, s) for s in (':root[data-theme="dark"] {', ':root:not([data-theme="light"]) {')]))
    spaces = [int(rem.replace(".", "").ljust(4, "0")) for rem in re.findall(r"--space-\w+: (\d(?:\.\d{3})?)rem;", css)]
    classes = [int(n) for n in re.findall(r"\.s(\d+) \{", css)]
    rows = "(Nat × Nat × Nat × Nat × Nat × Nat × Nat)"
    return "\n".join((
        "/-! Written by tools/facts.py from the site. Do not edit. -/",
        "namespace BeonuxTypographyProofs.Facts\n",
        f"/-- Text sizes in the table of the page Text styles, in px. -/\ndef sizes : List Nat := {same('sizes', [sizes(x) for x in LANGUAGES])}\n",
        f"/-- The chains on the page about the golden ratio. -/\ndef chains : List (List Nat) := {same('chains', [chains(x) for x in LANGUAGES])}\n",
        f"/-- Sizes that the style sheet can show. -/\ndef classes : List Nat := {classes}\n",
        f"/-- Spaces of the style sheet, in thousandths of the text size. -/\ndef spaces : List Nat := {spaces}\n",
        f"/-- Light of the channel values 0 to 255, in millionths, rounded down. -/\ndef light : Array Nat := #{[linear(c) for c in range(256)]}\n",
        "/-- Colour of the letters, colour behind them, and the least contrast in tenths. -/",
        lean("lightPairs", rows, [pair(light, *p) for p in PAIRS]),
        "/-- The same pairs when the site is dark. -/",
        lean("darkPairs", rows, [pair(dark, *p) for p in PAIRS]),
        "end BeonuxTypographyProofs.Facts\n",
    ))


def main():
    text = facts()
    if "--check" not in sys.argv:
        FACTS.write_text(text, encoding="utf-8")
    elif not FACTS.is_file() or FACTS.read_text(encoding="utf-8") != text:
        sys.exit("The Lean facts are out of date. Run python3 tools/facts.py")


if __name__ == "__main__":
    main()
