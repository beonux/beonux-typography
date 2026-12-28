# Development (beonux-typography)

You need Python 3.12 or later, Git and `ssg` 0.0.77. `make prove` also needs the Lean toolchain named in `proofs/lean-toolchain`.

| Command | What it does |
| --- | --- |
| `make preview` | Builds the site and serves it on http://127.0.0.1:8790/. |
| `make check` | Builds the site and checks links, fonts, headings, both languages and the Lean facts. |
| `make test` | Tests the programs in `tools/`. |
| `make coverage` | Fails if a line of a Python program in `tools/` never runs in a test. |
| `make prove` | Checks sizes, spaces and colours with Lean. |

## How it fits together

1. `tools/build_content.py` joins the pages with the shared labels and writes `content/`.
2. `tools/build_search.py` writes the search index and the Markdown copies.
3. `ssg` builds `public/`.
4. `tools/finish.py` gives each page one address, writes `sitemap.xml` and sets the no-break spaces of French.
5. `tools/check.py` checks what came out.
6. `tools/facts.py` writes the sizes, spaces and colours to `proofs/BeonuxTypographyProofs/Facts.lean`. Commit that file.

`tools/coverage.py` is the same file as in beonux-fonts.

## What Lean does not check

A faint picture lies behind every page. Lean does not see it, but checks the text against the worst picture there could be: all black in light, all white in dark. Lean does not check how a browser places the text.

See `AGENTS.md` for repository rules and versioning (`0.0.1` increments).
