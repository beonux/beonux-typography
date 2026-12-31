<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0001: Files on Cloudflare Workers

- **Status:** Accepted
- **Date:** 2026-12-29, written down on 2026-12-31
- **Decided by:** Sebastien Rousseau

## Context

The site needs no server that thinks. GitHub Pages can hand out files, but sets no headers of ours, and a change cannot be looked at before it is online.

## Decision

The site is hosted as static assets on Cloudflare Workers, like every website of the owner. A pull request gets a preview, and main goes online.

## What follows

- The headers for safety are in one file, `assets/worker-headers`.
- `wrangler` is needed to publish, with every package it brings. It is locked, and none of it reaches the site.
- Without the key of the owner nothing goes online.
