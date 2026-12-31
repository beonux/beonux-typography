"""Tests of the programs in tools/. Each one runs on a small site in a folder of its own."""

import contextlib
import importlib
import importlib.util
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
meaning = importlib.import_module("meaning")
ABOUT = "A description long enough for the check, which wants between one hundred and ten and one hundred and sixty letters in it."
CONFIG = 'site_name = "Type"\nsite_description = "How we use type"\n[i18n]\ndefault_locale = "en"\nlocales = ["en", "fr"]\n'
WORDS = {
    "en": "Titles use the display font.\n\n## Small text\n\nSmall text uses the caption font. Titles stay large.\n",
    "fr": "Les titres utilisent la police Display.\n\n## Petit texte\n\nLe petit texte utilise la police Caption.\n",
}


def load(name, root, called=None):
    """A program as a module that believes it lies in `root`."""
    spec = importlib.util.spec_from_file_location(called or name, ROOT / f"tools/{name}.py")
    module = importlib.util.module_from_spec(spec)
    module.__file__ = str(root / f"tools/{name}.py")
    spec.loader.exec_module(module)
    return module


def start(name, root, *arguments):
    """Run a program from its first line; return its exit status and what it prints."""
    said, status = io.StringIO(), 0
    with mock.patch.object(sys, "argv", [name, *arguments]), contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        try:
            load(name, root, "__main__")
        except SystemExit as end:
            status = end.code
    return int(status or 0), said.getvalue()


class Case(unittest.TestCase):
    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.root = Path(held.name)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


class SmallSite(Case):
    """A site with the pages and labels of the real one, and little text."""

    def setUp(self):
        super().setUp()
        self.write("ssg.toml", CONFIG)
        (self.root / "tools").mkdir()
        shutil.copy(ROOT / "tools/labels.toml", self.root / "tools")
        self.content = load("build_content", self.root)
        for lang, words in WORDS.items():
            for name in self.content.ORDER:
                head = f"title: {name}\ncrumb: {name}\nheadline: About {name}\nlead: What {name} is.\n"
                self.write(f"pages/{lang}/{name}.md", f"{head}---\n{words}")
        self.assertEqual(start("build_content", self.root)[0], 0)


class Content(SmallSite):
    def read(self, name):
        return (self.root / "content" / name).read_text(encoding="utf-8")

    def test_every_page_is_written_in_both_languages(self):
        for lang in ("", "fr/"):
            for name in [*self.content.ORDER, "404"]:
                self.assertTrue((self.root / f"content/{lang}{name}.md").is_file(), lang + name)

    def test_only_the_first_page_is_the_home_page(self):
        self.assertIn('is_home: "true"', self.read("index.md"))
        self.assertNotIn("is_home", self.read("family.md"))

    def test_first_and_last_page_have_one_neighbour(self):
        self.assertNotIn("prev_href", self.read("index.md"))
        self.assertIn('next_href: "/text-styles/"', self.read("index.md"))
        self.assertIn('prev_href: "/fr/in-your-app/"', self.read("fr/download.md"))
        self.assertNotIn("next_href", self.read("fr/download.md"))

    def test_headings_get_an_address_without_accents(self):
        self.assertIn('<h2 id="small-text">Small text</h2>', self.read("family.md"))
        self.assertEqual(self.content.slug("Écrire à l’œil : 2 règles"), "ecrire-a-l-il-2-regles")

    def test_the_page_that_is_open_is_marked_once(self):
        side, top = self.content.navigation(
            {n: ({"crumb": n}, "") for n in self.content.ORDER}, dict.fromkeys(self.content.GROUPS, "g"), "/", "index")
        self.assertEqual((side.count("aria-current"), top.count("aria-current")), (1, 0))

    def test_old_pages_do_not_stay(self):
        old = self.write("content/old.md", "")
        start("build_content", self.root)
        self.assertFalse(old.exists())


class Search(SmallSite):
    def setUp(self):
        super().setUp()
        self.search = load("build_search", self.root)

    def test_written_files_are_then_up_to_date(self):
        self.assertEqual(start("build_search", self.root, "--check")[0], 1)
        status, said = start("build_search", self.root)
        self.assertEqual((status, "written" in said), (0, True))
        status, said = start("build_search", self.root, "--check")
        self.assertEqual((status, "0 changed" in said), (0, True), said)

    def test_index_finds_a_word_in_its_section(self):
        start("build_search", self.root)
        index = json.loads((self.root / "assets/search-en.json").read_text(encoding="utf-8"))
        sections = {index["s"][i]["a"] for i in index["post"][self.search.stem("caption", "en")][::2]}
        self.assertEqual(sections, {"small-text"})
        self.assertEqual(len(index["pages"]), len(self.content.ORDER))

    def test_pages_name_three_related_pages(self):
        start("build_search", self.root)
        text = (self.root / "content/family.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("related_"), 6)

    def test_text_for_programs_lists_every_page(self):
        start("build_search", self.root)
        short = (self.root / "assets/_root/llms.txt").read_text(encoding="utf-8")
        for name in self.content.ORDER:
            self.assertIn(f"[About {name}]({name}.md)", short)

    def test_a_word_and_its_plural_meet(self):
        self.assertEqual(self.search.stem("titles", "en"), self.search.stem("title", "en"))
        self.assertEqual(self.search.stem("polices", "fr"), self.search.stem("police", "fr"))
        self.assertEqual(self.search.terms("The x and 9 titles", "en"), ["9", "titl"])

    def test_plain_text_has_no_markup(self):
        said = self.search.plain("| A | B |\n| --- | --- |\n| `one` | [two](/2) |\n\n- **bold**\n\n```\ncode\n```\n")
        self.assertEqual(said, "A: B.\none: two.\nbold")

    def test_headings_in_html_open_a_section_too(self):
        found = self.search.sections({"headline": "T"}, 'a\n<h2 id="here">H <b>i</b></h2>\nb\n')
        self.assertEqual([(s["a"], s["t"]) for s in found], [("", "T"), ("here", "H i")])
        found = self.search.sections({"headline": "T"}, "a\n## Été & x\nb\n")
        self.assertEqual((found[1]["a"], found[1]["md"].strip()), ("ete-x", "b"))

    def test_markdown_copy_keeps_headings_and_links(self):
        said = self.search.markdown_copy({"headline": "T"}, '<h2 id="a">A</h2>\n<p>See <a href="/b">b</a></p>\n')
        self.assertIn("## A", said)
        self.assertIn("See [b](/b)", said)

    def test_a_section_without_words_is_left_out(self):
        self.assertEqual(self.search.read_page(0, {"headline": "the"}, "", "en"), ([], [], {}))

    def test_words_that_keep_meeting_are_neighbours(self):
        count = self.search.Counter
        near = self.search.neighbours([count("abc"), count("abc"), count("xyz"), count("xyz"), count("q")])
        self.assertEqual((near["a"], near["y"], "q" in near), (["b", "c"], ["x", "z"], False))

    def test_likeness_does_not_depend_on_the_order(self):
        one, two = {"a": 0.6, "b": 0.8}, {"a": 1.0}
        self.assertEqual(meaning.cosine(one, two), meaning.cosine(two, one))


class Pack(Case):
    def fonts(self, *names):
        for name in names:
            self.write(f"public/fonts/ttf/{name}", name)
        for licence in ("Sans", "Sans-Mono", "Serif"):
            self.write(f"public/fonts/OFL-Beonux-{licence}.txt", licence)

    def test_every_font_is_in_the_zip_with_its_licence(self):
        self.fonts("beonux-display.ttf", "beonux-sans.ttf", "BeonuxSansMono-Bold.ttf", "beonux-serif.ttf")
        self.assertEqual(start("pack", self.root), (0, ""))
        pack = self.root / "public/fonts/beonux-fonts.zip"
        first = pack.read_bytes()
        with zipfile.ZipFile(pack) as held:
            names = {n.removeprefix("Beonux Fonts/") for n in held.namelist()}
            mono = held.read("Beonux Fonts/Beonux Sans Mono/OFL.txt")
        self.assertEqual(mono, b"Sans-Mono")
        self.assertEqual(names, {
            "README.txt", "Beonux Display/beonux-display.ttf", "Beonux Display/OFL.txt", "Beonux Sans/beonux-sans.ttf", "Beonux Sans/OFL.txt",
            "Beonux Sans Mono/BeonuxSansMono-Bold.ttf", "Beonux Sans Mono/OFL.txt", "Beonux Serif/beonux-serif.ttf", "Beonux Serif/OFL.txt"})
        start("pack", self.root)
        self.assertEqual(pack.read_bytes(), first)

    def test_a_missing_font_stops_the_build(self):
        self.fonts("beonux-display.ttf")
        with self.assertRaisesRegex(SystemExit, "no font files for Beonux Sans"):
            load("pack", self.root).main()


class SmallFonts(Case):
    """fontTools is not on every computer, so a stand-in of it says what it was asked for."""

    def setUp(self):
        super().setUp()
        self.tools = mock.MagicMock()
        parts = {"fontTools": self.tools, "fontTools.ttLib": self.tools.ttLib, "fontTools.varLib": self.tools.varLib, "fontTools.varLib.instancer": self.tools.instancer}
        held = mock.patch.dict(sys.modules, parts)
        held.start()
        self.addCleanup(held.stop)
        self.small = load("small_fonts", self.root)

    def test_the_style_sheet_names_the_same_characters(self):
        css = (ROOT / "_layouts/styles.css").read_text(encoding="utf-8")
        said = set(re.findall(r"unicode-range: ([^;]+);", css))
        self.assertEqual(len(said), 1)
        named = set()
        for part in said.pop().split(", "):
            first, _, last = part.removeprefix("U+").partition("-")
            named |= set(range(int(first, 16), int(last or first, 16) + 1))
        self.assertEqual(named, set(self.small.characters()))
        for name in self.small.NAMES:
            self.assertIn(f"/fonts/{name}-latin.woff2", css)
            self.assertTrue((ROOT / f"assets/_root/fonts/{name}-latin.woff2").is_file(), name)

    def test_only_a_font_with_weights_is_cut_to_some(self):
        self.tools.ttLib.TTFont.return_value.__contains__.side_effect = [True] + [False] * 5
        self.tools.subset.Options.return_value.layout_features = ["kern"]
        self.assertEqual(start("small_fonts", self.root), (0, ""))
        self.tools.instancer.instantiateVariableFont.assert_called_once_with(self.tools.ttLib.TTFont.return_value, {"wght": (400, 800)})
        self.assertEqual(self.tools.subset.Options.return_value.layout_features[-1], "tnum")
        saved = self.tools.ttLib.TTFont.return_value.save.call_args.args[0]
        self.assertEqual(saved.name, "beonux-sans-mono-latin.woff2")


class Check(Case):
    def page(self, name, body="<h1>T</h1>", title="Type", about=ABOUT):
        head = f'<title>{title}</title><meta name="description" content="{about}">'
        self.write(f"public/{name}", f"<html><head>{head}</head><body>{body}</body></html>")

    def run_check(self, css="", finish=True):
        self.write("_layouts/styles.css", css)
        self.write("public/assets/search-en.json", "{}")
        if finish:
            start("finish", self.root)
        return start("check", self.root)

    def both(self, body):
        self.page("index.html", body)
        self.page("fr/index.html", body)

    def test_a_good_site_passes(self):
        self.write("public/fonts/a.woff2", "")
        self.both('<h1>T</h1><h2 id="b">B</h2><a href="#b">b</a><a href="/fonts/a.woff2">a</a>'
                  '<a href="https://beonux.com">c</a><img src="https://cloudcdn.pro/a.svg">')
        status, said = self.run_check('src: url("/fonts/a.woff2"); url("https://cloudcdn.pro/b.svg")')
        self.assertEqual((status, said), (0, "2 pages checked, no faults\n"))

    def test_each_fault_is_named(self):
        faults = {
            "2 main headings": "<h1>A</h1><h1>B</h1>",
            "em dash in the text": "<h1>A \u2014 B</h1>",
            "1 inline styles": '<h1 style="color:red">A</h1>',
            "broken link /none": '<h1>A</h1><a href="/none">n</a>',
            "broken link #none": '<h1>A</h1><a href="#none">n</a>',
            "picture not on cloudcdn.pro: /a.png": '<h1>A</h1><img src="/a.png">',
        }
        for fault, body in faults.items():
            with self.subTest(fault):
                self.both(body)
                status, said = self.run_check()
                self.assertEqual((status, fault in said), (1, True), said)

    def test_each_page_has_one_address_and_is_on_the_map(self):
        self.both("<h1>T</h1>")
        self.page("404/index.html")
        self.page("fr/404/index.html")
        self.write("public/sitemap-en.xml", "")
        self.assertEqual(self.run_check()[0], 0)
        self.assertFalse((self.root / "public/sitemap-en.xml").exists())
        text = (self.root / "public/sitemap.xml").read_text(encoding="utf-8")
        self.assertEqual((text.count("<loc>"), "404" in text, 'hreflang="fr" href="https://typography.beonux.com/fr/"' in text), (2, False, True))
        second = '<h1>T</h1><a href="https://typography.beonux.com/fr/index.html">t</a>'
        self.both(second)
        said = self.run_check(finish=False)[1]
        self.assertIn("second address https://typography.beonux.com/fr/index.html", said)
        self.assertEqual(self.run_check()[0], 0)
        self.write("public/sitemap.xml", "")
        self.assertIn("site map: 0 addresses for 2 pages", self.run_check(finish=False)[1])

    def test_french_has_no_break_spaces_outside_code(self):
        self.both('<h1>Oui : « 72 000 » de 13 px !</h1><p title="a : b">c</p><code>d : 1 000</code>')
        self.assertEqual(self.run_check()[0], 0)
        self.assertIn('<h1>Oui_: «_72_000_» de 13_px_!</h1><p title="a : b">c</p><code>d : 1 000</code>', (self.root / "public/fr/index.html").read_text(encoding="utf-8").replace("\u00a0", "_"))
        self.assertNotIn("\u00a0", (self.root / "public/index.html").read_text(encoding="utf-8"))

    def test_a_table_is_named_after_its_heading(self):
        table = '<div role="region" aria-label="Table, scrollable horizontally"></div>'
        self.both(f'<h1>One "big" <b>name</b></h1>{table}<h2 id="s">Sizes</h2><p>a</p>{table}')
        self.assertEqual(self.run_check()[0], 0)
        for path, word in (("public/index.html", "Table: "), ("public/fr/index.html", "Tableau : ")):
            text = (self.root / path).read_text(encoding="utf-8")
            self.assertIn(f'aria-label="{word}One &quot;big&quot; name"', text)
            self.assertIn(f'aria-label="{word}Sizes"', text)
            self.assertNotIn("scrollable", text)

    def test_a_long_title_and_a_short_description_are_named(self):
        self.page("index.html", title="T" * 61, about="Short")
        self.page("fr/index.html")
        said = self.run_check()[1]
        self.assertIn("title has 61 characters", said)
        self.assertIn("description has 5 characters", said)

    def test_both_languages_must_match(self):
        self.page("index.html", "<h1>A</h1><h2>B</h2>")
        self.page("fr/index.html")
        self.page("only/index.html")
        said = self.run_check()[1]
        self.assertIn("French has 1 headings, English 2", said)
        self.assertIn("/only/: no French page", said)

    def test_fonts_must_be_there_and_pictures_at_home(self):
        self.both("<h1>T</h1>")
        said = self.run_check('url("/fonts/none.woff2") url(https://example.com/a.svg)')[1]
        self.assertIn("font missing: /fonts/none.woff2", said)
        self.assertIn("not on cloudcdn.pro: https://example.com/a.svg", said)


class Facts(Case):
    """The facts for Lean, read from a copy of the real style sheet and pages."""

    def setUp(self):
        super().setUp()
        for name in ("_layouts/styles.css", *(f"pages/{x}/{y}.md" for x in ("en", "fr") for y in ("text-styles", "golden-ratio"))):
            self.write(name, (ROOT / name).read_text(encoding="utf-8"))
        self.facts = self.write("proofs/BeonuxTypographyProofs/Facts.lean", "")

    def change(self, name, old, new):
        path = self.root / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_the_facts_in_git_are_those_of_the_site(self):
        start("facts", self.root)
        name = "proofs/BeonuxTypographyProofs/Facts.lean"
        self.assertEqual(self.facts.read_text(encoding="utf-8"), (ROOT / name).read_text(encoding="utf-8"))

    def test_old_facts_are_refused(self):
        facts = load("facts", self.root)
        with mock.patch.object(sys, "argv", ["facts", "--check"]):
            self.assertRaisesRegex(SystemExit, "out of date", facts.main)
            self.facts.write_text(facts.facts(), encoding="utf-8")
            facts.main()

    def test_languages_and_dark_colours_must_agree(self):
        self.change("pages/fr/text-styles.md", "| 13 px |", "| 14 px |")
        self.assertRaisesRegex(SystemExit, "sizes: these should be the same", load("facts", self.root).facts)
        self.change("pages/fr/text-styles.md", "| 14 px |", "| 13 px |")
        self.change("_layouts/styles.css", "    --ink: #f3f4f8;", "    --ink: #f3f4f9;")
        self.assertRaisesRegex(SystemExit, "dark colours", load("facts", self.root).facts)

    def test_the_worst_picture_is_black_in_light_and_white_in_dark(self):
        worst, css = load("facts", self.root).picture, "url: var(--beonux-wall);\n  opacity: 0.08;"
        self.assertEqual(worst(css, {"bg": "f7f6f2"})["picture"], "e3e2de")
        self.assertEqual(worst(css, {"bg": "0d0d18"})["picture"], "21212b")

    def test_the_light_of_a_channel_is_that_of_the_standard(self):
        light = load("facts", self.root).linear
        self.assertEqual([light(c) for c in (0, 10, 255)], [0, 3035, 10**6])
        for channel in range(11, 256):
            self.assertAlmostEqual(light(channel) / 10**6, ((channel / 255 + 0.055) / 1.055) ** 2.4, delta=1.1e-6)


class Coverage(Case):
    """The counter itself, on a repository with one program and one test."""

    def count(self, test, floor="100"):
        self.write("tests/test_a.py", test)
        with mock.patch("subprocess.check_output", return_value="a.py\0b\0tests/test_a.py\0gone.py\0"):
            return start("coverage", ROOT, floor, str(self.root))

    def setUp(self):
        super().setUp()
        self.write("a.py", "def f(x):\n    if x:\n        return 1\n    return 2\n")
        self.write("b", "#!/bin/sh\n")

    def test_a_line_that_never_runs_is_named(self):
        test = "import unittest, a\nclass T(unittest.TestCase):\n    def test(self): self.assertEqual(a.f(1), 1)\n"
        status, said = self.count(test)
        self.assertEqual((status, "never run: [4]" in said), (1, True), said)
        self.assertEqual(self.count(test, "50")[0], 0)

    def test_a_program_whose_lines_all_run_passes(self):
        test = "import unittest, a\nclass T(unittest.TestCase):\n    def test(self): self.assertEqual((a.f(1), a.f(0)), (1, 2))\n"
        status, said = self.count(test)
        self.assertEqual((status, "100.00%" in said), (0, True), said)

    def test_a_failing_test_fails_the_count(self):
        self.assertEqual(self.count("import unittest, a\nclass T(unittest.TestCase):\n    def test(self): self.fail(a.f(1) + a.f(0))\n")[0], 1)


if __name__ == "__main__":
    unittest.main()
