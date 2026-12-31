#!/usr/bin/env python3
"""Check the built site: links, fonts, pictures, headings, and that both languages match."""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
STYLES = Path(__file__).resolve().parent.parent / "_layouts/styles.css"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.images, self.ids, self.heads, self.inline = [], [], set(), [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.ids.add(a.get("id"))
        self.inline += "style" in a
        if tag in ("h1", "h2"):
            self.heads.append(tag)
        if tag in ("a", "link", "script") and (a.get("href") or a.get("src")):
            self.links.append(a.get("href") or a.get("src"))
        if tag == "img":
            self.images.append(a.get("src", ""))


def load():
    pages = {}
    for path in PUBLIC.rglob("*.html"):
        page = Page()
        page.text = path.read_text(encoding="utf-8")
        page.feed(page.text)
        pages["/" + str(path.relative_to(PUBLIC)).removesuffix("index.html")] = page
    return pages


def broken(link, here, pages):
    if not link.startswith(("/", "#")):
        return False
    path, _, anchor = link.partition("#")
    path = path or here
    if path in pages:
        return bool(anchor) and anchor not in pages[path].ids
    return not (PUBLIC / path.lstrip("/")).is_file()


def head_faults(name, page):
    """The title and the description, as a search engine shows them."""
    title = re.search(r"<title>(.*?)</title>", page.text, re.S).group(1)
    about = re.search(r'<meta name="?description"? content="([^"]*)"', page.text)
    size = len(about.group(1)) if about else 0
    if len(title) > 60:
        yield f"title has {len(title)} characters"
    if "404" not in name and not 110 <= size <= 160:
        yield f"description has {size} characters"


def page_faults(name, page, pages):
    """What is wrong with one page."""
    yield from head_faults(name, page)
    if page.heads.count("h1") != 1:
        yield f"{page.heads.count('h1')} main headings"
    if "\u2014" in re.sub(r"<script.*?</script>", "", page.text, flags=re.S):
        yield "em dash in the text"
    if page.inline:
        yield f"{page.inline} inline styles, which the page policy blocks"
    yield from (f"broken link {x}" for x in sorted(set(page.links)) if broken(x, name, pages))
    yield from (f"picture not on cloudcdn.pro: {x}" for x in page.images if not x.startswith("https://cloudcdn.pro/"))


def map_faults(pages):
    """The site map lists every page once, and nothing else. No page names a second address."""
    listed = re.findall(r"<loc>https://typography\.beonux\.com(/[^<]*)</loc>", (PUBLIC / "sitemap.xml").read_text(encoding="utf-8"))
    wanted = sorted(name for name in pages if "404" not in name)
    if sorted(listed) != wanted:
        yield f"site map: {len(listed)} addresses for {len(wanted)} pages, or other ones"
    for name, page in sorted(pages.items()):
        yield from (f"{name}: second address {x}" for x in page.links if x.startswith("https://typography.") and x.endswith("index.html"))


def language_faults(pages):
    """Each English page has a French one with the same headings."""
    for name, page in pages.items():
        other = pages.get("/fr" + name)
        if name.startswith("/fr/"):
            continue
        if other is None:
            yield f"{name}: no French page"
        elif other.heads != page.heads:
            yield f"{name}: French has {len(other.heads)} headings, English {len(page.heads)}"


def style_faults():
    """Every font and picture of the style is there, and on the right host."""
    css = STYLES.read_text(encoding="utf-8")
    for url in sorted(set(re.findall(r'url\(["\']?([^"\')]+)', css))):
        if url.startswith("/") and not (PUBLIC / url.lstrip("/")).is_file():
            yield f"font missing: {url}"
        elif url.startswith("http") and not url.startswith("https://cloudcdn.pro/"):
            yield f"not on cloudcdn.pro: {url}"


def main():
    pages = load()
    faults = [f"{n}: {f}" for n, p in sorted(pages.items()) for f in page_faults(n, p, pages)]
    faults += [*language_faults(pages), *map_faults(pages), *style_faults()]
    json.loads((PUBLIC / "assets/search-en.json").read_text(encoding="utf-8"))
    print("\n".join(faults) or f"{len(pages)} pages checked, no faults")
    return bool(faults)


if __name__ == "__main__":
    sys.exit(main())
