# Development (beonux-typography)

You need Python 3.12 or later, Git, `ssg` 0.0.77 and `rust-code-analysis-cli` 0.0.25. `make prove` also needs the Lean toolchain named in `proofs/lean-toolchain`.

| Command | What it does |
| --- | --- |
| `make build` | Builds the site into `public/`. |
| `make preview` | Builds the site and serves it on `http://127.0.0.1:8790/`. |
| `make check` | Builds the site and checks links, fonts, headings, both languages and the Lean facts. |
| `make test` | Tests the programs in `tools/`. |
| `make quick` | Runs the five checks that need no built site: names, links, complexity, packages and diagrams. Part of `make check`. |
| `make names` | Fails if a function or a test is not named after the rule of the standards. |
| `make links` | Follows the links between the files of this repository, and looks for one version in all places. Part of `make check`. |
| `make complexity` | Fails if a function gets harder to read than the standards allow. |
| `make dependencies` | Fails if a package from other people came in, or has no reason in `docs/DEPENDENCIES.md`. |
| `make diagrams` | Fails if a diagram has no figure line, legend or terms. |
| `make licences` | Fails if a file does not name its licence. Needs `reuse`. |
| `make coverage` | Fails if a line of a Python program in `tools/` never runs in a test. |
| `make scripts` | Uses the built site in Chrome, with keys and with a finger. Fails if a part of a script never runs. |
| `make bench` | Measures the scripts in Chrome and each step of the build, and fails over a limit. |
| `make live-pictures` | Asks cloudcdn.pro for every picture and film of the built site. The site goes online only when all are there. |
| `make prove` | Checks sizes, spaces and colours with Lean. |

`pre-commit install --hook-type pre-commit --hook-type pre-push` runs `make quick` before each commit and `make check` before each push. An editor that knows containers opens `.devcontainer`, which has all that `make check` and `make test` need.

CI tries this way with each push. The job Dev container starts from an empty Ubuntu and installs `ssg` with the command of the README. Then it runs `make check test` on a fresh copy of the repository.

## How it fits together

[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) shows the steps of the build. `tools/facts.py` writes the sizes, spaces and colours to `proofs/BeonuxTypographyProofs/Facts.lean`. Commit that file.

`tools/small_fonts.py` makes the files that end in `-latin.woff2`. Run it after you copy new fonts, and commit what it writes: `uv run --no-project --with fonttools --with brotli python tools/small_fonts.py`.

`tools/coverage.py` is the same file as in beonux-fonts.

`tests/chrome.py` gives Chrome its orders over two pipes, so no package is needed. The tests load the scripts as they are written, because the site serves them in a small form where a fault has no line. They also open every finished page on a phone and on a wide screen. Nothing may complain, and no page may be wider than its window. Every control must be at least 44 by 44 pixels, except a link inside a sentence.

## Publishing

`.github/workflows/pages.yml` publishes the site on Cloudflare: a preview for a pull request, the live site from main. It uses wrangler, locked in `tools/package-lock.json`. The environments `preview` and `production` of this repository each need the secret `CLOUDFLARE_API_TOKEN` and the variable `CLOUDFLARE_ACCOUNT_ID`. Without them no preview appears and nothing goes online.

## Releasing

`scripts/release.sh` writes the files of a release into `dist/`, and [docs/PACKAGING.md](docs/PACKAGING.md) shows how to try it. `.github/workflows/release.yml` does the same on GitHub: as a trial after a change of these files, and as a draft after a signed tag. The owner publishes the draft.

## What Lean does not check

A faint picture lies behind every page. Lean does not see it, but checks the text against the worst picture there could be: all black in light, all white in dark. Lean does not check how a browser places the text.

See `AGENTS.md` for repository rules and versioning (`0.0.1` increments).
