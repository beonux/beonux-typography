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


def french(page):
    """French keeps a sign, a unit or the end of a number on the line of what it belongs to. Tags, code and scripts stay."""
    parts = re.split(r"(<(?:script|style|code|pre|svg)\b.*?</(?:script|style|code|pre|svg)>|<[^>]*>)", page, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r" (?=[:;!?»])|(?<=«) |(?<=\d) (?=(?:\d{3}|px)\b)", "\u00a0", parts[i])
    return "".join(parts)


def name_tables(page, word):
    """The generator names every table the same, in English. Name each one after the heading above it."""
    parts, heading = re.split(r'(<h[12]\b.*?</h[12]>|aria-label="Table, scrollable horizontally")', page, flags=re.S), ""
    for i in range(1, len(parts), 2):
        if parts[i].startswith("<h"):
            heading = " ".join(re.sub(r"<[^>]*>", "", parts[i]).split()).replace('"', "&quot;")
        else:
            parts[i] = f'aria-label="{word}{heading}"'
    return "".join(parts)


def main():
    for page in PUBLIC.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        text = name_tables(text, "Tableau : " if "fr" in page.relative_to(PUBLIC).parts else "Table: ")
        text = re.sub(rf'(href="{SITE}/[^"]*?)index\.html"', r'\1"', text)
        page.write_text(french(text) if "fr" in page.relative_to(PUBLIC).parts else text, encoding="utf-8")
    for old in PUBLIC.glob("*sitemap*.xml"):
        old.unlink()
    (PUBLIC / "sitemap.xml").write_text(HEAD + "".join(map(entry, addresses())) + "</urlset>\n", encoding="utf-8")


if __name__ == "__main__":
    main()
