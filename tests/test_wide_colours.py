# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""The accents for screens with wide colours are as easy to read as the usual ones, which Lean checks."""

import re
import unittest
from pathlib import Path

STYLES = (Path(__file__).resolve().parents[1] / "_layouts/styles.css").read_text(encoding="utf-8")
USUAL, WIDE = STYLES.split("@media (color-gamut: p3)")
SRGB, P3 = (0.2126390059, 0.7151686788, 0.0721923154), (0.2289745641, 0.6917385218, 0.0792869141)


def luminance(red_green_blue, weights):
    """How bright a colour is: 0 is black and 1 is white."""
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in red_green_blue]
    return sum(part * weight for part, weight in zip(linear, weights, strict=True))


def usual(name):
    """The luminance of a token in light and in dark, from its first two values."""
    values = re.findall(rf"^\s*--{name}: #([0-9a-f]{{6}});", USUAL, re.M)[:2]
    return [luminance([int(value[at : at + 2], 16) / 255 for at in (0, 2, 4)], SRGB) for value in values]


def wide(name):
    """The same for a token in Display P3, which has one value for light and two equal ones for dark."""
    values = re.findall(rf"--{name}: color\(display-p3 ([\d. ]+)\);", WIDE)
    return [luminance([float(part) for part in value.split()], P3) for value in values]


class WideColourTests(unittest.TestCase):
    """Three tokens have a second value for such screens."""

    def test_wide_accents_are_as_bright_as_the_usual_ones(self):
        """Within one part in a hundred, so that the contrast stays."""
        for name in ("accent", "accent-hover", "focus"):
            light, dark = usual(name)
            for expected, found in zip((light, dark, dark), wide(name), strict=True):
                with self.subTest(name):
                    self.assertAlmostEqual(found / expected, 1, delta=0.01)

    def test_wide_accents_reach_seven_to_one_on_every_ground(self):
        """The page, a raised panel, and the row under the pointer."""
        for ground in ("bg", "surface", "surface-soft"):
            for behind, front in zip(usual(ground), wide("accent")[:2], strict=True):
                with self.subTest(ground):
                    self.assertGreaterEqual((max(behind, front) + 0.05) / (min(behind, front) + 0.05), 7)


if __name__ == "__main__":
    unittest.main()
