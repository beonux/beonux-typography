<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0003: The search runs in the browser

- **Status:** Accepted
- **Date:** 2026-12-28, written down on 2026-12-31
- **Decided by:** the author of the code. The owner confirms it with the signed release.

## Context

A search needs an index. It can lie on a server that gets each question, or in the browser.

## Decision

The build writes one index for each language. The browser loads it when the search is used, and answers with sentences that stand on a page. When no page answers, the search says so.

## What follows

- What a reader types stays in the browser.
- An answer is a quote with its page, never a sentence that a machine made up.
- The index grows with the site. `make bench` holds the time of an answer to 16 ms.
