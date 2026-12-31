<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Threat model (beonux-typography)

The site is a folder of files. It has no accounts, no forms that send anything and no server of its own. What can go wrong is that somebody changes the files, or that a page is used against its reader.

| # | Threat | What stops it | Shown by |
| :--- | :--- | :--- | :--- |
| T1 | A script of a stranger runs in a page | The policy in each page allows scripts from the site's own address only, and no page has one inside | `page_faults` in [check.py](../tools/check.py) refuses inline styles; [scripts.py](../tests/scripts.py) fails when a page complains |
| T2 | Another site shows ours in a frame and steers the clicks | `X-Frame-Options` and `frame-ancestors 'none'` | [worker-headers](../assets/worker-headers) |
| T3 | What a reader types leaves the browser | The search is answered from an index that the browser loads, and nothing is sent | [docs-search.js](../assets/docs-search.js) |
| T4 | A font is exchanged for another one | Fonts are in Git, and releases have checksums and a record of who built them | [VERIFYING.md](VERIFYING.md) |
| T5 | The tool that publishes has a fault | It is locked with every package it brings, runs none of their scripts, and a known fault stops the run | [pages.yml](../.github/workflows/pages.yml) |
| T6 | A change from outside goes online | Only main goes online, and the key for it is in an environment that no pull request can use | [pages.yml](../.github/workflows/pages.yml) |

## What is not stopped

- **Cloudflare and cloudcdn.pro.** Who controls them controls what a reader gets.
- **The generator.** `ssg` runs on the computer that builds. Its version is fixed, and `cargo install --locked` takes the packages that belong to it.

## Reports

[SECURITY.md](../SECURITY.md) says how to report a fault in private.
