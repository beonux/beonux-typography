# beonux-typography

The website typography.beonux.com: how Beonux uses type, in English and French. It uses the theme of the Beonux handbook.

- Write in `pages/en` and `pages/fr`. The shared labels are in `tools/labels.toml`.
- `make preview` builds the site and serves it on http://127.0.0.1:8790/.
- `make check` must pass before the site goes online. It fails while a finished font is missing.
- `make coverage` tests the programs, and `make prove` checks sizes, spaces and colours with Lean. See [DEVELOPMENT.md](DEVELOPMENT.md).

The fonts in `assets/_root/fonts` are copies from beonux-fonts. Replace them only with released files.

## Build

You need Python 3.12 or later and `ssg` 0.0.77:

```sh
cargo install --locked --version 0.0.77 ssg
make preview
```

## Status

Version 0.0.1 is not online yet. The Worker settings are in `wrangler.jsonc`, but nothing deploys the site.

Before it goes online, merge this repository and beonux-fonts to `main`. The links to edit a page and to get the fonts point there, and lead nowhere until then.

## Licence

The code is under MIT or Apache 2.0, as you prefer. The fonts are under the SIL Open Font License 1.1. The Beonux name, the b symbol and the wordmark are not included: they are the property of Sebastien Rousseau.
