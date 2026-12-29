# Contributing to beonux-typography

1. Branch from `main` as `feat/v<next-version>`. Never commit directly to `main`.
2. Run `make check`, `make scripts` and `make coverage`. Run `make prove` too if you change a size, a space or a colour.
3. Add no third-party dependency without approval.
4. Open a pull request against `main`.

## Changing a page

Write the same change in `pages/en` and `pages/fr`. Both languages have the same headings in the same order. Use short sentences and plain words. Do not use the em dash.

## Changing a size, a space or a colour

Change it in `_layouts/styles.css`, or in the page that names it. Then run `python3 tools/facts.py` and `make prove`. Text needs a contrast of 7 to 1, and lines and marks need 3 to 1, in light and in dark.

## Changing a font

Fonts are drawn in [beonux-fonts](https://github.com/beonux/beonux-fonts). Copy finished files only, from a commit whose Lean check is green.
