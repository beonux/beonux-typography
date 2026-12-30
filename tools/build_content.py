#!/usr/bin/env python3
"""Join each page in pages/<language>/ with the shared labels and write content/."""

import json
import re
import shutil
import tomllib
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://typography.beonux.com/"
REPO = "https://github.com/beonux/beonux-typography"
ORDER = ["index", "text-styles", "the-x", "controls", "family", "golden-ratio", "in-your-app", "download"]
GROUPS = {"grp_guides": ORDER[:4], "grp_family": ORDER[4:6], "grp_use": ORDER[6:]}


def slug(text):
    plain = unicodedata.normalize("NFKD", text.lower())
    plain = "".join(c for c in plain if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def read(path):
    head, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    return dict(line.split(": ", 1) for line in head.splitlines()), body


def address(base, name):
    return base if name == "index" else f"{base}{name}/"


def link(href, text, current=False):
    mark = ' aria-current="page"' if current else ""
    return f'<li><a href="{href}"{mark}>{text}</a></li>'


def navigation(pages, labels, base, here):
    side = []
    for key, names in GROUPS.items():
        items = "".join(link(address(base, n), pages[n][0]["crumb"], n == here) for n in names)
        side.append(f'<p class="side-h">{labels[key]}</p><ul class="side-list">{items}</ul>')
    top = "".join(
        link(address(base, n), pages[n][0]["crumb"], n == here) for n in ("text-styles", "the-x", "family", "download")
    )
    return "".join(side), top


def neighbours(pages, base, here):
    at, out = ORDER.index(here), {}
    if at:
        out |= {"prev_href": address(base, ORDER[at - 1]), "prev_label": pages[ORDER[at - 1]][0]["crumb"]}
    if at + 1 < len(ORDER):
        out |= {"next_href": address(base, ORDER[at + 1]), "next_label": pages[ORDER[at + 1]][0]["crumb"]}
    return out


def page(pages, labels, lang, name):
    meta, body = pages[name]
    base = "/" if lang == "en" else f"/{lang}/"
    side, top = navigation(pages, labels, base, name)
    heads = re.findall(r"^## (.+)$", body, re.M)
    group = next(k for k, names in GROUPS.items() if name in names)
    out = (
        labels
        | meta
        | neighbours(pages, base, name)
        | {
            "site_url": SITE,
            "form_origin": SITE.rstrip("/"),
            "site_path": "/",
            "base_path": "/",
            "locale_path": base,
            "home_rel": base.lstrip("/"),
            "layout": "doc",
            "schema": "page",
            "changefreq": "monthly",
            "translation_key": "home" if name == "index" else name,
            "group_label": labels[group],
            "side_html": side,
            "nav_html": top,
            "toc_html": "".join(link("#" + slug(h), h) for h in heads),
            "md_url": f"{base}{name}.md",
            "edit_href": f"{REPO}/blob/main/pages/{lang}/{name}.md",
            "issues_href": f"{REPO}/issues",
            "licence_href": f"{REPO}/blob/main/LICENSE",
            "security_href": f"{REPO}/blob/main/SECURITY.md",
        }
    )
    if name == "index":
        out["is_home"] = "true"
    return front(out) + re.sub(
        r"^## (.+)$", lambda m: f'<h2 id="{slug(m.group(1))}">{m.group(1)}</h2>', body, flags=re.M
    )


def front(values):
    return "---\n" + "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in values.items()) + "---\n"


def not_found(pages, labels, lang):
    base = "/" if lang == "en" else f"/{lang}/"
    _, top = navigation(pages, labels, base, "")
    return front(
        labels
        | {k[4:]: v for k, v in labels.items() if k.startswith("404_")}
        | {
            "site_url": SITE,
            "form_origin": SITE.rstrip("/"),
            "site_path": "/",
            "base_path": "/",
            "locale_path": base,
            "layout": "404",
            "translation_key": "404",
            "nav_html": top,
            "crumb": "404",
            "robots": "noindex, follow",
            "issues_href": f"{REPO}/issues",
            "licence_href": f"{REPO}/blob/main/LICENSE",
            "security_href": f"{REPO}/blob/main/SECURITY.md",
        }
    )


def main():
    every = tomllib.loads((ROOT / "tools/labels.toml").read_text(encoding="utf-8"))
    shutil.rmtree(ROOT / "content", ignore_errors=True)
    for lang, labels in every.items():
        out = ROOT / "content" / ("" if lang == "en" else lang)
        out.mkdir(parents=True)
        pages = {n: read(ROOT / "pages" / lang / f"{n}.md") for n in ORDER}
        for name in ORDER:
            (out / f"{name}.md").write_text(page(pages, labels, lang, name), encoding="utf-8")
        (out / "404.md").write_text(not_found(pages, labels, lang), encoding="utf-8")


if __name__ == "__main__":
    main()
