<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-typography</h1>

<p align="center">
  How Beonux uses type, and how you can too: eight pages in English and French, as a website.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-typography/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-typography/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux-typography/tree/main"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-393D8F?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-typography"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-typography?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19075"><img src="https://img.shields.io/cii/percentage/19075?style=for-the-badge&amp;label=OpenSSF%20Best%20Practices&amp;logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg?style=for-the-badge" alt="Licence: MIT OR Apache-2.0" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/Python-3.12-93450a.svg?style=for-the-badge&amp;logo=python" alt="Python 3.12" height="28" /></a>
</p>

<p align="center">
  There is no demo here: <code>make preview</code> shows the whole website on your computer.
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The beonux-typography ecosystem**

- [The beonux-typography ecosystem](#the-beonux-typography-ecosystem)

**Site reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use beonux-typography](#when-not-to-use-beonux-typography)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

The site is not online yet. To read it, clone this repository and build it on your computer.

```sh
git clone --depth 1 https://github.com/beonux/beonux-typography.git
cd beonux-typography
cargo install --locked --version 0.0.77 ssg
```

---

## Requirements

You need Git, Make, Python 3.12 or later, and [ssg](https://crates.io/crates/ssg) 0.0.77, which Cargo installs. The Python programs use the standard library only. `make check` also needs `rust-code-analysis-cli` 0.0.25 from Cargo. `make scripts` and `make bench` also need Google Chrome or Chromium, and `make prove` needs [Lean](https://lean-lang.org/).

---

## Quick Start

```sh
make preview
```

Then open `http://127.0.0.1:8790/`.

---

## The beonux-typography ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-app-store](https://github.com/beonux/beonux-app-store) | Apps: find and get what does a task. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-inventory](https://github.com/beonux/beonux-inventory) | Search everything that Beonux is made of. | System |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | What you find | Status |
| :--- | :--- | :--- |
| Pages | Typography, text styles, the x, the font family, the golden ratio, controls, in your app, download | Written |
| Languages | English and French, with the same headings | Written |
| Download | TrueType and web files of the seven fonts, and one ZIP | Works |
| Search | Finds sections and quotes answers, in the browser | Works |
| Colours | Light, dark, or as the system says | Works |
| Touch | Every control is at least 44 by 44 pixels, except links inside a sentence | Tested |
| Address | typography.beonux.com | Not online |

---

## Ecosystem comparison

| Project | Start here for | What you get |
| :--- | :--- | :--- |
| beonux-typography | How to use the fonts | Sizes, weights, examples and rules, as a website |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | The fonts themselves | Font files, their sources and their build |

---

## Benchmarks

`make bench` measures the site in Chrome and each step of the build. These figures are from 28 December 2026, on a PC with 24 processors. It did other work at the same time, so a quiet one is faster. Each is the middle one of many runs. A middle figure over its limit fails, here and in CI.

| What | Middle | Slowest of 20 | Limit |
| :--- | ---: | ---: | ---: |
| main.js, theme-init.js: a page is ready | 43.8 ms | 198.7 ms | 500 ms |
| main.js: change the colours | 1.8 ms | 3.0 ms | 16 ms |
| type-try.js: change the size | 0.2 ms | 1.2 ms | 16 ms |
| docs-search.js: answer a question | 3.0 ms | 4.6 ms | 16 ms |
| tools/build_content.py | 18.1 ms | 21.5 ms | 250 ms |
| tools/build_search.py | 78.4 ms | 123.2 ms | 1000 ms |
| tools/finish.py | 36.9 ms | 38.4 ms | 500 ms |
| tools/check.py | 71.5 ms | 110.3 ms | 1000 ms |
| tools/facts.py --check | 25.9 ms | 37.6 ms | 500 ms |

---

## Features

### The search stays on the page

The words you type are compared with an index that the site brings along. Nothing you type leaves your browser. An answer is a quote from a page, with a link to it. When no page answers, the search says so.

### Every part of every script runs in a test

`make scripts` opens the finished site in a real Chrome and uses it as a reader does, with keys and with a finger. It fails if a part of a script never runs. `make coverage` asks the same of every line of the Python programs.

### Sizes and colours are proved

`make prove` checks two things with Lean. The text sizes and spaces follow the golden ratio where the pages say so. Text reaches a contrast of 7 to 1 in light and in dark. [DEVELOPMENT.md](DEVELOPMENT.md) says what Lean does not check.

---

## Configuration

The name of the site, its languages and its address are in [ssg.toml](ssg.toml). The labels that all pages share are in [tools/labels.toml](tools/labels.toml). The settings of the Cloudflare Worker are in [wrangler.jsonc](wrangler.jsonc).

---

## Examples

Change a page and see it:

1. Write in `pages/en` and make the same change in `pages/fr`.
2. Run `make preview`.

---

## When not to use beonux-typography

- **You want the font files.** Take them from [beonux-fonts](https://github.com/beonux/beonux-fonts). The ones here are copies.
- **You want a theme for your own site.** The pages and the build are made for this one.

---

## Development

```sh
make check scripts coverage prove
```

Read [CONTRIBUTING.md](CONTRIBUTING.md) before you change a page, a size or a font.

---

## Security

The site keeps one thing in your browser: the colours you chose. It has no forms and no trackers. Its policy lets it load scripts, styles and fonts from its own address only, and pictures and films from cloudcdn.pro. Report a vulnerability through the [security policy](SECURITY.md), not a public issue.

---

## Documentation

- [Use and write the site](docs/USER-MANUAL.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Decisions](docs/adr/README.md)
- [Dependencies](docs/DEPENDENCIES.md): what comes from elsewhere, and why
- [Packaging](docs/PACKAGING.md)
- [Threat model](docs/THREAT_MODEL.md)
- [Check a signature](docs/VERIFYING.md)
- [Development](DEVELOPMENT.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [Support](SUPPORT.md)

---

## Stability guarantees

Before version 0.1.0, addresses and headings can change between releases. The [changelog](CHANGELOG.md) names each change.

---

## License

The code is under [MIT or Apache-2.0](LICENSE), as you prefer. The fonts are under the SIL Open Font License 1.1. The Beonux name, the b symbol and the wordmark are not included: they are the property of Sebastien Rousseau.
