import BeonuxTypographyProofs.Facts

/-! The sizes, spaces and colours of the site, held against the rules.
    The facts come from the style sheet and the pages. A faint picture lies over the page colour, so the rules also
    hold the text against that colour with black or white mixed in, which is worse than any picture can be. -/
namespace BeonuxTypographyProofs.Site

/-- `next` is the whole number nearest to `size` × (1 + √5) / 2.
    With d = 2 next − size, this says (d − 1)² < 5 size² < (d + 1)², which needs no root. -/
def goldenNext (size next : Nat) : Bool :=
  size < next && (2 * next - size - 1)^2 < 5 * size^2 && 5 * size^2 < (2 * next - size + 1)^2

/-- Every number of a chain is the golden next of the one before. -/
def goldenChain : List Nat → Bool
  | a :: b :: rest => goldenNext a b && goldenChain (b :: rest)
  | _ => true

theorem next_of_13 : goldenNext 13 21 = true ∧ goldenNext 13 20 = false ∧ goldenNext 13 22 = false := by
  decide +kernel

/-- Both chains on the page follow the golden ratio. -/
theorem chains_golden : Facts.chains.all goldenChain = true := by decide +kernel

/-- Together the chains are the sizes of the table: nothing more, nothing less, nothing twice. -/
theorem chains_are_the_sizes :
    (Facts.chains.flatten.all Facts.sizes.contains && Facts.sizes.all Facts.chains.flatten.contains &&
      Facts.chains.flatten.length == Facts.sizes.length) = true := by decide +kernel

/-- The style sheet can show every size that the page names. -/
theorem sizes_can_be_shown : Facts.sizes.all Facts.classes.contains = true := by decide +kernel

/-- Each space is the sum of the two before it, as the powers of the golden ratio are. -/
def sums : List Nat → Bool
  | a :: b :: c :: rest => a + b == c && sums (b :: c :: rest)
  | _ => true

theorem spaces_golden :
    (Facts.spaces.length == 7 && sums Facts.spaces && goldenChain Facts.spaces) = true := by decide +kernel

/-- `light` is the light of a channel in millionths, rounded down: channel / 255 / 12.92 up to 10, and
    ((channel / 255 + 0.055) / 1.055) ^ 2.4 above. Both sides stand to the fifth power, so all numbers are whole. -/
def bracket (channel light : Nat) : Bool :=
  if channel ≤ 10 then
    light * 329460 ≤ channel * 10^8 && channel * 10^8 < (light + 1) * 329460
  else
    light^5 * 269025^12 ≤ (1000 * channel + 14025)^12 * 10^30 &&
    (1000 * channel + 14025)^12 * 10^30 < (light + 1)^5 * 269025^12

theorem light_right :
    (Facts.light.size == 256 && (List.range 256).all fun c => bracket c Facts.light[c]!) = true := by decide +kernel

/-- Light of a colour, never too high, in units of 10⁻¹⁰. The true light is at most 10⁴ units higher. -/
def dim (r g b : Nat) : Nat :=
  2126 * Facts.light[r]! + 7152 * Facts.light[g]! + 722 * Facts.light[b]!

/-- The brighter colour at its lowest against the darker one at its highest still has the contrast needed. -/
def brighter (above below need : Nat) : Bool :=
  need * (below + 10^4 + 5 * 10^8) ≤ 10 * (above + 5 * 10^8)

def contrast : Nat × Nat × Nat × Nat × Nat × Nat × Nat → Bool
  | (r, g, b, r', g', b', need) =>
    brighter (dim r g b) (dim r' g' b') need || brighter (dim r' g' b') (dim r g b) need

/-- Black on white is 21 to 1. Rounding costs less than a tenth. The first link colour of this site was too pale. -/
theorem contrast_can_fail :
    contrast (0, 0, 0, 255, 255, 255, 209) = true ∧ contrast (0, 0, 0, 255, 255, 255, 211) = false ∧
    contrast (67, 73, 200, 247, 246, 242, 70) = false := by decide +kernel

theorem light_site_readable : Facts.lightPairs.all contrast = true := by decide +kernel

theorem dark_site_readable : Facts.darkPairs.all contrast = true := by decide +kernel

end BeonuxTypographyProofs.Site
