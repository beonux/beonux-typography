<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0004: Lean checks the numbers

- **Status:** Accepted
- **Date:** 2026-12-28, written down on 2026-12-31
- **Decided by:** Sebastien Rousseau

## Context

The site says that sizes follow the golden ratio and that text is easy to read. A style sheet changes quickly, and such a sentence is then wrong without anybody seeing it.

## Decision

`tools/facts.py` reads sizes, spaces and colours from the style and the pages. Lean checks them against the rules on every push.

## What follows

- A colour with too little contrast stops the build.
- Whoever changes a number has to write the facts again.
- Lean sees numbers, not pages. How a browser places the text is checked in Chrome.
