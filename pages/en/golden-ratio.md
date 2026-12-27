title: The golden ratio in our type | Beonux Typography
description: One number, about 1.618, links our text sizes, the curves of our titles and the opening of the x. See what follows it, what does not, and how we check.
crumb: The golden ratio
headline: The golden ratio
lead: One number links our sizes, our curves and our x. We do not only say so. A computer proof checks the finished fonts.
---
## Sizes

Take a size, multiply it by about 1.618, round it, and you have the next one. Two short chains give all seven sizes.

- 11, 18, 29
- 13, 21, 34, 55

<div class="specimen">
<p class="f-display w6"><span class="f-sans s13">a</span> <span class="f-sans s21">a</span> <span class="s34">a</span> <span class="s55">a</span></p>
<p class="cap">13, 21, 34 and 55 px</p>
</div>

## Curves

The round letters of Beonux Display are a little fuller than those of Beonux Sans. The step between the two is a power of the golden ratio.

<div class="specimen">
<p class="f-sans s55 w6">Bonne nuance</p>
<p class="cap">Beonux Sans</p>
<p class="f-display s55 w6">Bonne nuance</p>
<p class="cap">Beonux Display</p>
</div>

## The x

The opening of [the x](/the-x/) is the width of its stroke, divided by a power of the golden ratio.

## What does not follow it

We would rather tell you than let you find out.

- **Letter heights and spacing in normal text.** They come from Inter, the open font that Beonux Sans is built on. They make small text easy to read, so we keep them.
- **The x in the thinnest weights.** Its opening has a smallest size, so that it never closes on screen.
- **Very small corners.** Points of a letter sit on a grid. On a tiny curve, that rounding hides the exact step, so we count these apart.

## How we check

We measure the finished font files, not our drawings. Then [Lean](https://lean-lang.org/), a program that checks proofs, compares the curves and the x with the rule. It does this again on every change.

The measurements and the proof are open. You can run them yourself from the [font repository](https://github.com/beonux/beonux-fonts).
