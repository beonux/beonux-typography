<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# What comes from other people

A reader gets the pages, the fonts and one style sheet from elsewhere. Everything else on this list only helps to build and to check.

`dependency-baseline.json` holds the number of packages in the lock files, and `make dependencies` fails when it grows. A new package needs the owner's yes by name.

## Packages

| Package | Where it is fixed | Why it is here |
| :--- | :--- | :--- |
| `wrangler` | `tools/package-lock.json` | Puts the site on Cloudflare. It brings the other packages of that file, and none reaches the site. |
| `ruff` | `.github/ruff.txt` | Checks our Python in CI. Approved by the owner on 28 December 2026. |

## In the site

| Part | Licence | Why it is here |
| :--- | :--- | :--- |
| Beonux Sans, Sans Mono, Serif and their cuts | OFL-1.1 | What the site is about. Made in [beonux-fonts](https://github.com/beonux/beonux-fonts), from Inter and Source Serif. |
| `_layouts/skeletonic.min.css` | MIT | The base of the style, by the same author |

## Programs

| Program | Why it is here |
| :--- | :--- |
| Python | Runs the build and the checks. Only its standard library. |
| `ssg` 0.0.77 | Makes the site from the pages, by the same author. Cargo installs it. |
| Google Chrome or Chromium | Uses the site as a reader does, in `make scripts` and `make bench` |
| Lean | Checks sizes, spaces and colours, in `make prove` |
| `rust-code-analysis-cli` 0.0.25 | Measures how hard a function is to read, in `make complexity` |
| `reuse` 6.3.0 with `chardet` 7.8.0 | Checks that every file names its licence |
| fontTools and Brotli | Make the small font files, by hand and only after a new font came |

## GitHub Actions

Each one is fixed to a commit, and Dependabot proposes newer ones.

| Action | Why it is here |
| :--- | :--- |
| `actions/checkout` | Brings the code of the commit into the job |
| `actions/upload-artifact`, `actions/download-artifact` | Hand the checked site from one job to the next |
| `actions/attest-build-provenance` | Records which commit and run built the files of a release |
| `github/codeql-action` | Looks for faults in the code, and shows what Scorecard found |
| `leanprover/lean-action` | Installs Lean and builds the proofs |
| `ossf/scorecard-action` | Measures how the repository is kept, from outside |
