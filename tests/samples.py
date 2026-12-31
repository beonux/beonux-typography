"""Made-up pieces of pages for tests/scripts.py: parts of the theme that no page uses yet, and a small index."""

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
