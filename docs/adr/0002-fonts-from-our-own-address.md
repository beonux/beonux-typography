<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0002: Fonts from our own address

- **Status:** Accepted
- **Date:** 2026-12-28, written down on 2026-12-31
- **Decided by:** the author of the code. The owner confirms it with the signed release.

## Context

A page can load fonts from a service. That service then learns who reads what, and the page waits for a second address.

## Decision

The site hands out the fonts itself, as copies from beonux-fonts. A small file with Latin letters comes first, and until it is there the browser uses a font of the computer that is as wide.

## What follows

- Nobody else learns who reads.
- A text page loads about 140 KB of fonts in the place of about 700 KB, and its lines stay where they are.
- The copies can grow old. They come only from a commit of beonux-fonts whose checks are green.
