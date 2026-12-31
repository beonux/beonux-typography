<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Architecture of beonux-typography

The site is a folder of files. Nothing runs on a server: a build makes the files, checks look at them, and Cloudflare hands them out.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    PAGES["<b>Pages</b><br/>pages/en, pages/fr"]:::ingress
    FONTS["<b>Fonts</b><br/>copies from beonux-fonts"]:::ingress
    PREPARE["<b>Prepare</b><br/>build_content.py, build_search.py"]:::control
    SSG["<b>Generator</b><br/>ssg 0.0.77 with _layouts/"]:::control
    FINISH["<b>Finish</b><br/>finish.py, pack.py, prepare_publishing.py"]:::control
    PUBLIC["<b>The site</b><br/>public/"]:::storage
    CHECK["<b>Checks</b><br/>check.py, Lean, Chrome"]:::security
    CLOUD["<b>Cloudflare</b><br/>hands out the files"]:::control
    PAGES --> PREPARE
    PREPARE --> SSG
    SSG --> FINISH
    FONTS --> FINISH
    FINISH --> PUBLIC
    PUBLIC --> CHECK
    CHECK -->|"no fault"| CLOUD
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. From a page to the reader - the pages are joined with the shared labels, the generator makes the site, and only a site without a fault goes online.

**Legend:** blue is what people write or draw, amber is a program or a service, grey is what is kept, green is a check. An arrow shows where the files go.

**Terms & units:** ssg: the static site generator of the same author. Lean: a language in which a proof is checked by a program.

## The steps

| Step | Program | What it does |
| :--- | :--- | :--- |
| 1 | `tools/build_content.py` | Joins the pages with the shared labels and writes `content/` |
| 2 | `tools/build_search.py`, `tools/meaning.py` | Writes the search index and the Markdown copies |
| 3 | `ssg` | Builds `public/` with the templates of `_layouts/` |
| 4 | `tools/finish.py` | Gives each page one address, writes `sitemap.xml` and sets the no-break spaces of French |
| 5 | `tools/pack.py` | Puts the TrueType files and their licences into `beonux-fonts.zip` |
| 6 | `tools/prepare_publishing.py` | Removes what nobody can use, and adds the page for lost visitors, the security contact and the headers |
| 7 | `tools/check.py` | Checks links, fonts, headings and both languages |
| 8 | `tools/facts.py` | Writes sizes, spaces and colours as facts that Lean holds against the rules |

## In the browser

| Script | What it does |
| :--- | :--- |
| `_layouts/theme-init.js` | Sets the colours that the reader chose before the page is drawn |
| `_layouts/main.js` | Colours, menu, language, copying, and the moving opening |
| `assets/docs-search.js` | Loads the index of its language when the search is used, and answers from it |
| `assets/type-try.js` | Shows the reader's own words in a font and a size |

Every page can be read without a script. The search and the trying of fonts then do nothing.

## What is where

| Folder | What is in it |
| :--- | :--- |
| `pages/` | What people read, in English and French |
| `_layouts/` | Templates, style and scripts of every page |
| `assets/` | The search, the fonts and what the host needs |
| `tools/` | The programs of the build |
| `scripts/` | Checks of the repository itself |
| `tests/` | Tests of both, and of the site in Chrome |
| `proofs/` | The rules in Lean |

`content/`, `public/` and the search files come out of the build. They are not in Git.
