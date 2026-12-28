#!/usr/bin/env python3
"""Finish the built site: one address for each page, and a site map that lists them all."""

import re
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
SITE = "https://typography.beonux.com"
HEAD = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'


def addresses():
    """The path of every page except the error pages, English first."""
    found = ["/" + str(p.relative_to(PUBLIC)).removesuffix("index.html") for p in PUBLIC.rglob("index.html")]
    return sorted((a for a in found if "404" not in a), key=lambda a: (a.startswith("/fr/"), a))


def entry(path):
    english = "/" + path.removeprefix("/fr/").removeprefix("/")
    links = (("en", english), ("fr", "/fr" + english), ("x-default", english))
    others = "".join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{SITE}{to}"/>' for lang, to in links)
    return f"<url><loc>{SITE}{path}</loc>{others}</url>\n"


def main():
    for page in PUBLIC.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        page.write_text(re.sub(rf'(href="{SITE}/[^"]*?)index\.html"', r'\1"', text), encoding="utf-8")
    for old in PUBLIC.glob("*sitemap*.xml"):
        old.unlink()
    (PUBLIC / "sitemap.xml").write_text(HEAD + "".join(map(entry, addresses())) + "</urlset>\n", encoding="utf-8")


if __name__ == "__main__":
    main()
