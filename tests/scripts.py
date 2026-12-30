"""Tests of the scripts of the site, in a real Chrome: python3 tests/scripts.py, after `make build`.

Fails too when a part of a script never runs in a test."""

import json
import re
import sys
import time
import unittest

from chrome import ROOT, SCRIPTS, Browser, Site

SEEN = "e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden' }"
# What the theme can do and no page of the site uses yet.
MORE = """
<div data-tabs><div class="tab-panel"><p class="tab-label">Shell</p><pre>one\n</pre></div><div class="tab-panel"><pre>two</pre></div></div>
<div class="term"><div class="term-bar"></div><pre>three</pre></div>
<div class="prose"><pre><code data-lang="css">four</code></pre><pre>five</pre></div>
<button id="ask" data-ask="Which fonts can I download?">Ask</button>
<ul class="toc-list"><li><a href="#nowhere">Nowhere</a></li></ul><p id="editable" contenteditable>Words</p>
"""
LINKS = '<link rel="alternate" hreflang="" href="/"><link rel="alternate" hreflang="fr" href="/fr/family/"><link rel="alternate" hreflang="de" href="http://[">'
INDEX = {
    "stop": ["the", "a", "is"], "stem": [["ies", "y"], ["s", ""]], "min": 3, "avg": 10,
    "syn": {"typefac": ["font"], "nowhere": []}, "near": {"font": ["letter"]},
    "pages": [{"u": "/one/", "t": "One", "g": "Guide"}, {"u": "/two/", "t": "Two", "g": ""}],
    "s": [
        {"p": 0, "a": "", "t": "Fonts", "l": 12, "x": "Every font of the family is free to use in your app. A letter keeps its shape at all sizes."},
        {"p": 0, "a": "big", "t": "Big titles", "l": 9, "x": "A font for big titles is drawn with finer curves than the font of small text. " + "It goes on and on. " * 3},
        {"p": 0, "a": "c", "t": "Third", "l": 8, "x": "font"},
        {"p": 0, "a": "d", "t": "Fourth", "l": 8, "x": "The fourth section of this page says font once more, and stays out of the list."},
        {"p": 1, "a": "long", "t": "Long", "l": 60, "x": "The letter " + "carries many quiet words " * 12 + "until the end"},
        {"p": 1, "a": "bare", "t": "Kerning", "l": 2, "x": "Too short"},
        {"p": 1, "a": "head", "t": "Ligature", "l": 5, "x": "This sentence never names what its heading names."},
    ],
    "post": {"font": [0, 2, 1, 2, 2, 1, 3, 1], "letter": [0, 1, 4, 1], "big": [1, 1], "kern": [5, 1], "kerning": [5, 1], "ligatur": [6, 1], "2026": [4, 1], "app": [0, 1], "every": [0, 1], "free": [0, 1]},
}


def as_written(name):
    """A page of the site that loads the scripts as they are written, so that each line counts."""
    page = (ROOT / f"public/{name}index.html").read_text(encoding="utf-8")
    page = re.sub(r'<script src="/(?:assets/)?([a-z-]+)\.\w+\.js"( defer)?[^>]*>', r'<script src="/\1.js"\2>', page)
    return re.sub(r"/assets/docs-search\.\w+\.js", "/docs-search.js", page)
# Where the opening of every Beonux site stands, so that nothing jumps from one site to the other: the height of the
# header, the left edge of the logo, the top of title and button, and left, top and width of the computers.
# This table is the same in all repositories. Change it in all of them, or in none.
PLACES = {(1920, 945): (65, 106, 126, 361, 489, 430, 942), (1440, 900): (65, 79, 124, 344, 275, 412, 890),
          (1280, 720): (65, 70, 117, 307, 325, 371, 631), (820, 1106): (61, 45, 124, 292, 138, 437, 544),
          (390, 664): (61, 20, 112, 339, 12, 426, 367)}
NAMES = ("header height", "logo", "title", "button", "left of the computers", "top of the computers", "width of the computers")
PLACES_JS = """(async () => {
  await document.fonts.ready;
  scrollTo(0, 0);
  await new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
  const box = name => document.querySelector(name)?.getBoundingClientRect();
  const title = document.querySelector('.opening h1'), computers = box('.opening .machines');
  if (!title || !computers) return null;
  const words = document.createRange();
  words.selectNodeContents(title.lastChild);
  return [box('.site-header').height, box('.site-header .brand').left, words.getBoundingClientRect().top,
          box('.opening .btn').top, computers.left, computers.top, computers.width];
})()"""


class Scripts(unittest.TestCase):
    """Every test opens a page and does what a reader would do."""

    @classmethod
    def setUpClass(cls):
        page = as_written("family/")
        page = page.replace("</article>", MORE + "</article>").replace("<head>", "<head>" + LINKS)
        small = page.replace("/assets/search-en.json", "/small.json")
        plain = '<!DOCTYPE html><html class="no-js"><body>{}<script src="/theme-init.js"></script><script src="/{}"></script></body></html>'
        tools = '<div class="masthead"></div><button id="mode-toggle"></button><i id="mode-state">System</i><details class="ap-lang"><summary>Language</summary></details><details class="ap-lang"></details>'
        Site.extra = {
            "/all/": (200, "text/html", page),
            "/start/": (200, "text/html", as_written("")),
            "/debut/": (200, "text/html", as_written("fr/")),
            "/small/": (200, "text/html", small),
            "/broken/": (200, "text/html", page.replace("/assets/search-en.json", "/broken.json")),
            "/bare/": (200, "text/html", plain.format("", "main.js")),
            "/bare-search/": (200, "text/html", plain.format("", "docs-search.js")),
            "/few/": (200, "text/html", plain.format(tools, "main.js")),
            "/small.json": (200, "application/json", json.dumps(INDEX)),
            "/broken.json": (200, "application/json", "{"),
        }
        cls.chrome = Browser()

    @classmethod
    def tearDownClass(cls):
        cls.left = cls.chrome.never_run()
        cls.chrome.close()

    def setUp(self):
        Site.stay = False
        self.run_js, self.until, self.key = self.chrome.run, self.chrome.until, self.chrome.key

    def text(self, selector):
        return self.run_js(f"document.querySelector({json.dumps(selector)}).textContent")

    def click(self, selector):
        self.run_js(f"document.querySelector({json.dumps(selector)}).click()")

    def leave_with_enter(self):
        """Open the chosen answer, and wait until the browser has asked for its page."""
        Site.stay, before = True, Site.stayed
        self.key("Enter", 13)
        end = time.monotonic() + 5
        while Site.stayed == before and time.monotonic() < end:
            time.sleep(0.01)
        self.assertEqual(Site.stayed, before + 1)
        # The answer of the site has to come back as well, or the page would still be left.
        self.run_js("new Promise(done => setTimeout(done, 100))")

    def search(self, words):
        """Write into the search field, and wait until its panel speaks of these words."""
        self.run_js("document.querySelector('#find-q').focus()")
        self.until("window.DocsFind")
        # Without the line of the search before, or the wait below would end at once.
        self.run_js("document.querySelector('.find-status')?.remove()")
        self.run_js(f"(i => {{ i.value = {json.dumps(words)}; i.dispatchEvent(new Event('input')) }})(document.querySelector('#find-q'))")
        self.until("!/Loading/.test(document.querySelector('.find-status')?.textContent ?? 'Loading')")

    # The colour scheme

    def test_the_opening_picture_ends_inside_every_window(self):
        """What a browser leaves of common screens, down to a small phone and a phone on its side."""
        windows = (2560, 1300), (1920, 945), (1512, 850), (1440, 789), (1366, 625), (1280, 600), (1024, 768), (820, 1106), (390, 664), (375, 553), (360, 640), (844, 340)
        for path in ("/start/", "/debut/"):
            self.chrome.open(path)
            for width, height in windows:
                self.chrome.call("Emulation.setDeviceMetricsOverride", width=width, height=height, deviceScaleFactor=1, mobile=width < 600)
                over = self.chrome.run("document.fonts.ready.then(() => Math.round(document.querySelector('.machines').getBoundingClientRect().bottom - innerHeight))")
                self.assertLessEqual(over, 0, f"{path} at {width} by {height}")

    def test_the_opening_stands_where_every_beonux_site_has_it(self):
        """Nothing may jump when a reader goes from one site to another. Two pixels are allowed."""
        # The places are those of a window without a scroll bar, as on a phone or a Mac.
        self.chrome.call("Emulation.setScrollbarsHidden", hidden=True)
        self.addCleanup(self.chrome.call, "Emulation.setScrollbarsHidden", hidden=False)
        for path in ("/", "/fr/"):
            self.chrome.open(path)
            for (width, height), places in PLACES.items():
                with self.subTest(path, width=width):
                    self.chrome.call("Emulation.setDeviceMetricsOverride", width=width, height=height, deviceScaleFactor=1, mobile=width < 600)
                    far = {name: f"{round(seen)}, not {place}" for name, place, seen in zip(NAMES, places, self.run_js(PLACES_JS), strict=True) if abs(seen - place) > 2}
                    self.assertEqual(far, {})

    def test_colours_go_from_the_system_to_light_and_dark(self):
        self.chrome.open("/all/", first="localStorage.clear()")
        seen = []
        for _ in range(4):
            seen.append(self.run_js("[document.documentElement.dataset.theme ?? null, localStorage.getItem('docs-theme'), document.querySelector('#mode-state').textContent]"))
            self.click("#mode-toggle")
        self.assertEqual(seen, [[None, None, "System"], ["light", "light", "Porcelain"], ["dark", "dark", "Dusk"], [None, None, "System"]])

    def test_the_kept_colours_are_there_before_the_page(self):
        self.chrome.open("/all/", first="localStorage.setItem('docs-theme', 'dark')")
        self.assertEqual(self.run_js("[document.documentElement.dataset.theme, document.documentElement.className]"), ["dark", ""])
        self.run_js("localStorage.clear()")

    def test_colours_change_where_nothing_can_be_kept(self):
        self.chrome.open("/few/", first="Object.defineProperty(window, 'localStorage', {get() { throw new Error('private') }})")
        for wanted in ("Light", "Dark", "System"):
            self.click("#mode-toggle")
            self.assertEqual(self.text("#mode-state"), wanted)
        self.assertEqual(self.chrome.faults(), [])

    # The bar, the menu and the folds

    def test_the_page_scrolls_clear_of_the_bar(self):
        self.chrome.open("/all/")
        height = self.run_js("document.querySelector('.masthead').getBoundingClientRect().height")
        style = "(n => document.documentElement.style.getPropertyValue(n))"
        self.assertEqual(self.run_js(f"['--masthead-h', '--masthead-pos'].map({style})"), [f"{-(-height // 1):g}px", "sticky"])
        self.run_js("scrollTo(0, document.querySelector('.related a').getBoundingClientRect().top + scrollY - 5)")
        self.run_js("document.querySelector('.related a').focus({preventScroll: true})")
        self.assertGreaterEqual(self.run_js("document.querySelector('.related a').getBoundingClientRect().top"), height + 7)
        self.run_js("document.querySelector('.brand').focus(); document.dispatchEvent(new Event('focusin'))")

    def test_the_bar_goes_away_on_a_low_screen(self):
        self.chrome.open("/all/", 1280, 200)
        self.assertEqual(self.run_js("document.documentElement.style.getPropertyValue('--masthead-pos')"), "relative")
        self.run_js("document.querySelector('.related a').focus()")

    def test_the_menu_opens_and_the_folds_follow_the_width(self):
        self.chrome.open("/all/", 390, 800)
        self.assertFalse(self.run_js("document.querySelector('.doc-side').open || document.querySelector('.doc-toc').open"))
        self.chrome.touch("#nav-toggle")
        self.until("document.querySelector('#site-nav').classList.contains('is-open')")
        self.assertEqual(self.run_js("document.querySelector('#nav-toggle').getAttribute('aria-expanded')"), "true")
        self.click("#nav-toggle")
        self.assertEqual(self.run_js("document.querySelector('#nav-toggle').getAttribute('aria-expanded')"), "false")
        self.chrome.call("Emulation.setDeviceMetricsOverride", width=1000, height=800, deviceScaleFactor=1, mobile=False)
        self.until("document.querySelector('.doc-side').open && !document.querySelector('.doc-toc').open")
        self.chrome.call("Emulation.setDeviceMetricsOverride", width=1400, height=800, deviceScaleFactor=1, mobile=False)
        self.until("document.querySelector('.doc-toc').open")

    def test_the_contents_mark_the_section_being_read(self):
        self.chrome.open("/all/")
        self.run_js("document.querySelector('#beonux-serif').scrollIntoView({behavior: 'instant'})")
        self.until("document.querySelectorAll('.toc-list [aria-current]').length === 1")

    # Copying

    def test_code_is_copied_from_the_tab_that_is_open(self):
        self.chrome.open("/all/")
        copied = "navigator.clipboard.readText()"
        self.assertEqual(self.run_js("[...document.querySelectorAll('[role=tab]')].map(t => t.textContent)"), ["Shell", "2"])
        self.click("[data-tabs] .copy-btn")
        self.until("document.querySelector('[data-tabs] .copy-btn').textContent === 'Copied'")
        self.assertEqual(self.run_js(copied), "one")
        self.click("[role=tab]:nth-child(2)")
        self.click("[data-tabs] .copy-btn")
        self.until(f"{copied}.then(t => t === 'two')")
        self.run_js("document.querySelectorAll('.tab-panel').forEach(p => p.hidden = true)")
        self.click("[data-tabs] .copy-btn")
        self.until(f"{copied}.then(t => t === '')")
        self.until("document.querySelector('[data-tabs] .copy-btn').textContent === 'Copy'")

    def test_every_piece_of_code_has_its_own_button(self):
        self.chrome.open("/all/")
        self.assertEqual(self.run_js("[...document.querySelectorAll('.code-bar span')].map(s => s.textContent)"), ["css", ""])
        self.click(".term .copy-btn")
        self.until("navigator.clipboard.readText().then(t => t === 'three')")
        self.run_js("Object.defineProperty(navigator, 'clipboard', {value: undefined})")
        self.click(".code-wrap .copy-btn")
        self.assertEqual(self.text(".code-wrap .copy-btn"), "Copy")

    def test_the_arrows_go_through_the_tabs(self):
        self.chrome.open("/all/")
        self.click(".tab-list")
        self.run_js("document.querySelector('.tab-list').dispatchEvent(new KeyboardEvent('keydown', {key: 'ArrowRight'}))")
        open_tab = "document.querySelector('[role=tab][aria-selected=true]').textContent"
        self.assertEqual(self.run_js(open_tab), "Shell")
        self.run_js("document.querySelector('[role=tab]').focus()")
        seen = []
        for name in ("ArrowRight", "ArrowRight", "ArrowLeft", "a"):
            self.key(name)
            seen.append(self.run_js(open_tab))
        self.assertEqual(seen, ["2", "Shell", "2", "2"])

    def test_the_page_is_copied_as_markdown(self):
        self.chrome.open("/all/")
        self.click("[data-copy-md]")
        self.until("navigator.clipboard.readText().then(t => t.includes('# The font family'))")
        Site.stay = True
        self.run_js("document.querySelector('[data-copy-md]').setAttribute('data-copy-md', '/gone.md')")
        self.click("[data-copy-md]")
        self.until("performance.getEntriesByName(location.origin + '/gone.md').length > 0")
        self.run_js("new Promise(done => setTimeout(done, 200))")

    # The opening

    def test_the_opening_moves_and_can_be_paused(self):
        """It moves while someone can see it, and stops for the button and out of sight."""
        held = "document.querySelector('[data-stage]').classList.contains('paused')"
        for page in ("/start/", "/debut/"):
            with self.subTest(page):
                self.chrome.open(page, first="HTMLMediaElement.prototype.play = () => Promise.reject(new Error('no film'))")
                self.run_js("document.querySelector('[data-stage]').scrollIntoView({behavior: 'instant', block: 'center'})")
                # Two pictures later the browser has said whether the opening is in sight.
                self.run_js("new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(done, 100))))")
                self.until(f"document.querySelector('.moving') && !{held}")
                self.click(".motion-toggle")
                self.assertEqual(self.run_js(f"[{held}, document.querySelector('.motion-toggle').ariaPressed]"), [True, "true"])
                self.click(".motion-toggle")
                self.assertFalse(self.run_js(held))
                self.run_js("scrollTo({top: document.body.scrollHeight, behavior: 'instant'})")
                self.until(held)

    def test_the_opening_rests_for_someone_who_wants_less_motion(self):
        self.chrome.call("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
        self.addCleanup(self.chrome.call, "Emulation.setEmulatedMedia", features=[])
        self.chrome.open("/start/")
        self.assertEqual(self.run_js("[!!document.querySelector('.moving'), document.querySelector('.motion-toggle').hidden]"), [False, True])

    # The languages

    def test_the_language_menu_leads_to_the_same_page(self):
        self.chrome.open("/all/")
        self.assertEqual(self.run_js("document.querySelector('.ap-lang-item[data-lang=fr]').getAttribute('href')"), "/fr/family/")

    def test_the_language_menu_stays_in_the_window(self):
        self.chrome.open("/all/", 390, 800)
        moved = "document.querySelector('.ap-lang-menu').style.translate"
        for side in ("left: -60px; right: auto", "left: auto; right: -300px"):
            self.run_js(f"document.querySelector('.ap-lang').open = false; document.querySelector('.ap-lang-menu').style.cssText = 'position: fixed; {side}'")
            self.click(".ap-lang summary")
            self.until(f"{moved} !== ''")
            box = self.run_js("(r => [r.left, r.right])(document.querySelector('.ap-lang-menu').getBoundingClientRect())")
            self.assertTrue(7 <= box[0] and box[1] <= 383, box)
        self.run_js("dispatchEvent(new Event('resize'))")

    def test_the_language_menu_closes_from_outside_and_with_escape(self):
        self.chrome.open("/all/")
        is_open = "document.querySelector('.ap-lang').open"
        self.click(".ap-lang summary")
        self.click("h1")
        self.assertFalse(self.run_js(is_open))
        self.key("Escape")
        self.click(".ap-lang summary")
        self.run_js("document.querySelector('.ap-lang-item').focus()")
        self.key("Escape")
        self.assertEqual(self.run_js(f"[{is_open}, document.activeElement.className]"), [False, "ap-lang-toggle"])
        self.click(".ap-lang summary")
        self.run_js("document.activeElement.blur()")
        self.key("Escape")
        self.assertFalse(self.run_js(is_open))
        self.chrome.open("/few/")
        self.run_js("document.querySelectorAll('.ap-lang').forEach(b => { b.open = true; b.tabIndex = 0; b.focus() })")
        self.key("Escape")
        self.assertEqual(self.run_js("document.querySelectorAll('.ap-lang[open]').length"), 0)

    # The search

    def test_the_keys_open_the_search(self):
        self.chrome.open("/all/")
        at_search = "document.activeElement.id === 'find-q'"
        self.assertEqual(self.text("[data-kbd]"), "Ctrl K")
        self.key("/", 191)
        self.assertTrue(self.run_js(at_search))
        self.key("/", 191, text="/")
        self.assertEqual(self.run_js("document.activeElement.value"), "/")
        self.run_js("document.activeElement.blur()")
        self.key("k", 75, 2)
        self.assertTrue(self.run_js(at_search))
        self.run_js("document.querySelector('#editable').focus()")
        self.key("/", 191)
        self.assertFalse(self.run_js(at_search))

    def test_a_mac_shows_its_own_key(self):
        self.chrome.open("/all/", first="Object.defineProperty(navigator, 'platform', {value: 'MacIntel'})")
        self.assertEqual(self.text("[data-kbd]"), "\u2318 K")

    def test_a_question_is_answered_with_its_sources(self):
        self.chrome.open("/all/", 390, 800)
        self.click("#ask")
        self.until("document.querySelector('.find-cite')")
        self.assertTrue(self.run_js("document.querySelector('#find').classList.contains('is-shown')"))
        self.assertTrue(self.run_js("[...document.querySelectorAll('.find-sources a')].every(a => a.pathname.startsWith('/'))"))
        self.run_js("document.querySelector('#ask').dataset.ask = ''; document.querySelector('#find-q').value = ''")
        self.click("#ask")
        self.assertTrue(self.run_js("document.querySelector('#find-panel').hidden"))

    def test_the_arrows_choose_and_enter_opens(self):
        self.chrome.open("/small/")
        self.search("fonts")
        self.assertEqual(self.text(".find-status"), "4 sections found")
        chosen = "document.querySelector('.find-opt[aria-selected=true]')?.id ?? null"
        seen = []
        for name in ("ArrowDown", "ArrowDown", "ArrowUp", "ArrowUp", "x"):
            self.key(name)
            seen.append(self.run_js(chosen))
        self.assertEqual(seen, ["find-o-0", "find-o-1", "find-o-0", "find-o-3", "find-o-3"])
        self.leave_with_enter()
        self.run_js("document.activeElement.blur(); document.querySelector('#find-q').focus()")
        self.assertFalse(self.run_js("document.querySelector('#find-panel').hidden"))

    def test_escape_closes_and_then_empties(self):
        self.chrome.open("/small/")
        self.search("big font")
        self.key("Escape")
        self.assertEqual(self.run_js("[document.querySelector('#find-panel').hidden, document.querySelector('#find-q').value]"), [True, "big font"])
        self.key("Escape")
        self.assertEqual(self.run_js("[document.querySelector('#find-q').value, document.activeElement.tagName]"), ["", "BODY"])
        self.search("big font")
        self.assertFalse(self.run_js("document.querySelector('#find-panel').hidden"))
        self.run_js("document.querySelector('h1').dispatchEvent(new PointerEvent('pointerdown', {bubbles: true}))")
        self.assertTrue(self.run_js("document.querySelector('#find-panel').hidden"))
        self.key("ArrowDown")
        self.leave_with_enter()

    def test_words_are_found_as_a_reader_writes_them(self):
        """A plural, a slip, a synonym, the start of a word, a year, and a word that is nowhere."""
        self.chrome.open("/small/")
        first = {"Fonts": "Fonts", "ligatrue": "Ligature", "typefaces": "Big titles", "ker": "Kerning", "2026": "Long", "9": None, "xyzzyq": None, "the": None, "nowheres": None}
        for words, wanted in first.items():
            with self.subTest(words):
                self.search(words)
                self.run_js("new Promise(done => setTimeout(done, 90))")
                self.assertEqual(self.run_js("document.querySelector('.find-title')?.textContent ?? null"), wanted)

    def test_an_answer_is_given_only_when_there_is_one(self):
        self.chrome.open("/small/")
        for words, wanted in {"is every font free?": True, "kerning?": False, "xyzzyq?": False, "ligature?": False, "font zebra quagga walrus?": False}.items():
            with self.subTest(words):
                self.search(words)
                self.run_js("new Promise(done => setTimeout(done, 90))")
                self.assertEqual(self.run_js("!!document.querySelector('.find-answer .find-cite')"), wanted)

    def test_enter_asks_when_nothing_is_chosen(self):
        self.chrome.open("/small/")
        self.search("letter")
        self.assertFalse(self.run_js("!!document.querySelector('.find-answer')"))
        self.key("Enter", 13)
        self.assertTrue(self.run_js("!!document.querySelector('.find-answer')"))

    def test_the_answers_close_when_the_reader_goes_on(self):
        self.chrome.open("/small/")
        shown = "!document.querySelector('.find-panel').hidden"
        self.search("font")
        self.assertTrue(self.run_js(shown))
        self.run_js("document.querySelector('.brand').focus()")
        self.assertFalse(self.run_js(shown))
        self.search("letter")
        self.run_js("document.activeElement.blur()")
        self.assertFalse(self.run_js(shown))

    def test_a_broken_index_breaks_nothing_else(self):
        self.chrome.open("/broken/")
        self.run_js("document.querySelector('#find-q').focus()")
        self.until("window.DocsFind")
        self.run_js("DocsFind.ask('font')")
        self.assertEqual(self.text(".find-status"), "Loading")
        self.assertEqual(self.chrome.faults(), [])

    def test_words_written_before_the_index_came_are_searched(self):
        self.chrome.open("/small/")
        self.run_js("document.querySelector('#find-q').value = 'font'; document.querySelector('#find-q').focus()")
        self.until("document.querySelectorAll('.find-opt').length === 4")

    # The fonts, and a page with nothing on it

    def test_a_reader_tries_a_font(self):
        self.chrome.open("/all/")
        self.run_js("""for (const [name, value] of [['font', 'f-serif'], ['weight', '300'], ['size', '21']]) {
            const e = document.querySelector(`[data-try=${name}]`); e.value = value; e.dispatchEvent(new Event('input', {bubbles: true})) }""")
        got = self.run_js("(e => [e.className, getComputedStyle(e).fontWeight, getComputedStyle(e).fontSize])(document.querySelector('.type-try-sample'))")
        self.assertEqual(got, ["type-try-sample f-serif", "300", "21px"])

    def test_a_page_without_any_of_it_has_no_fault(self):
        for page in ("/bare/", "/bare-search/"):
            self.chrome.open(page)
            self.run_js("document.body.tabIndex = 0; document.body.focus(); dispatchEvent(new Event('resize'))")
            self.assertEqual(self.chrome.faults(), [])

    # The site as it is served

    def test_a_phone_does_not_jump_while_it_loads(self):
        """The folds close and our fonts come late. Below 0.1 is good, half of it is allowed here."""
        watch = "window.moved = 0; new PerformanceObserver(all => all.getEntries().forEach(one => { moved += one.value })).observe({type: 'layout-shift', buffered: true})"
        self.chrome.call("Network.enable")
        self.chrome.call("Network.setCacheDisabled", cacheDisabled=True)
        Site.slow_fonts = 0.4
        for page in ("/", "/fr/"):
            for width in (320, 360, 390, 412):
                with self.subTest(page, width=width):
                    self.chrome.open(page, width, first=watch)
                    self.until("document.fonts.ready.then(() => [...document.fonts].some(f => /^\"?Beonux Display\"?$/.test(f.family) && f.status === 'loaded'))")
                    # Two pictures later the browser has said what moved.
                    self.run_js("new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(done, 100))))")
                    self.assertLess(self.run_js("moved"), 0.05)
        Site.slow_fonts = 0.0
        self.chrome.call("Network.setCacheDisabled", cacheDisabled=False)

    def test_the_controls_on_their_page_stand_on_the_golden_steps(self):
        """21 between two rows, 8 between a name and its control on a phone, 44 high, and one edge on each side."""
        measure = """(() => {
            const box = document.querySelector('.controls').getBoundingClientRect(), of = e => e.getBoundingClientRect(), seen = new Set();
            const rows = [...document.querySelectorAll('.controls .pair')];
            rows.forEach((row, at) => {
                const [name, control] = [...row.children].map(of), put = (what, size) => seen.add(`${what} ${Math.round(size)}`);
                if (at) put('row', of(row).top - of(rows[at - 1]).bottom);
                put('name', innerWidth < 720 ? control.top - name.bottom : control.left - name.right);
                put('right edge', box.right - control.right);
                row.querySelectorAll('.btn, input[type=text], select, .pick, .line').forEach(e => put('high', of(e).height));
            });
            return [...seen].sort() })()"""
        for page in ("/controls/", "/fr/controls/"):
            for width, name, edge in ((320, 8, 22), (390, 8, 22), (768, 21, 35), (1280, 21, 35)):
                with self.subTest(page, width=width):
                    self.chrome.open(page, width)
                    self.assertEqual(self.run_js(measure), ["high 44", f"name {name}", f"right edge {edge}", "row 21"])

    def test_no_page_complains_and_every_control_fits_a_finger(self):
        """At least 44 by 44, except links inside a sentence, on a phone and on a wide screen."""
        small = f"""[...document.querySelectorAll('a, button, input, select, summary, [role=textbox]')].filter({SEEN}).filter(e => {{
            const r = e.getBoundingClientRect(), said = e.closest('p, li, td, dd, h1, h2, h3');
            const words = said && [...said.querySelectorAll('a')].reduce((text, link) => text.replace(link.textContent, ''), said.textContent);
            const inside = e.tagName === 'A' && getComputedStyle(e).display === 'inline' && /\\p{{L}}/u.test(words ?? '');
            return !inside && !e.closest('.skip-link') && (r.width < 43.5 || r.height < 43.5) }}).map(e => `${{e.tagName}} ${{e.className}} "${{e.textContent.trim().slice(0, 30)}}" ${{Math.round(e.getBoundingClientRect().width)}}x${{Math.round(e.getBoundingClientRect().height)}}`)"""
        for path in sorted((ROOT / "public").rglob("index.html")):
            for width in (390, 1280):
                page = "/" + str(path.relative_to(ROOT / "public")).removesuffix("index.html")
                with self.subTest(page, width=width):
                    self.chrome.open(page, width)
                    self.assertEqual(self.run_js(small), [])
                    if self.run_js("document.querySelector('#nav-toggle').getClientRects().length > 0"):
                        self.click("#nav-toggle")
                        self.assertEqual(self.run_js(small), [], "with the menu open")
                    self.assertEqual(self.run_js("document.documentElement.scrollWidth <= innerWidth"), True)
                    # A picture is fetched when it is near, so the page may complain of it after it has loaded.
                    self.chrome.quiet()
                    self.assertEqual(self.chrome.faults(), [])


def main():
    """Run the tests; then name each line of a script with a part that never ran."""
    done = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Scripts))
    total = missed = 0
    for path, (left, lines) in Scripts.left.items():
        total, missed = total + lines, missed + len(left)
        if left:
            print(f"[scripts] {SCRIPTS[path].relative_to(ROOT)}: {len(left)} of {lines} lines have a part that never runs: {left}")
    print(f"[scripts] {100 * (total - missed) / total:.2f}% of {total} lines, 100% needed")
    return 0 if done.wasSuccessful() and not missed else 1


if __name__ == "__main__":
    sys.exit(main())
