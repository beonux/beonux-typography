"""How long the scripts of the site and the programs in tools/ take: python3 tests/bench.py, after `make build`.

Each figure is the middle one of many runs, in milliseconds. A busy computer gives higher ones."""

import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from chrome import ROOT, Browser

QUESTIONS = ["font", "golden ratio", "Which fonts can I download?", "typgraphy", "How large is a title?", "x", "mono italic", "Is the licence free for an app?"]
SEARCH = """(async () => {
  const field = document.querySelector('#find-q'), panel = document.querySelector('#find-panel'), times = [];
  for (let turn = 0; turn < 40; turn++) for (const words of %s) {
    const start = performance.now();
    window.DocsFind.ask(words);
    panel.getBoundingClientRect();
    times.push(performance.now() - start);
  }
  return times;
})()"""
SCHEME = """(() => { const button = document.querySelector('#mode-toggle'), times = [];
  for (let turn = 0; turn < 300; turn++) { const start = performance.now(); button.click(); document.body.getBoundingClientRect(); times.push(performance.now() - start) }
  return times })()"""
TRY = """(() => { const size = document.querySelector('[data-try=size]'), sample = document.querySelector('.type-try-sample'), times = [];
  for (let turn = 0; turn < 300; turn++) { size.value = 11 + turn % 78; const start = performance.now(); size.dispatchEvent(new Event('input', {bubbles: true})); sample.getBoundingClientRect(); times.push(performance.now() - start) }
  return times })()"""
LOAD = "(n => [n.domContentLoadedEventEnd - n.startTime])(performance.getEntriesByType('navigation')[0])"


def in_the_browser():
    """The scripts as the site serves them."""
    chrome = Browser()
    try:
        loads = []
        for _ in range(20):
            chrome.open("/family/")
            loads += chrome.run(LOAD)
        yield "main.js, theme-init.js: a page is ready", loads
        yield "main.js: change the colours", chrome.run(SCHEME)
        yield "type-try.js: change the size", chrome.run(TRY)
        chrome.run("document.querySelector('#find-q').focus()")
        chrome.until("window.DocsFind")
        chrome.run("DocsFind.ask('font')")
        chrome.until("document.querySelector('.find-opt')")
        yield "docs-search.js: answer a question", chrome.run(SEARCH % QUESTIONS)
    finally:
        chrome.close()


def in_tools():
    """Each step of `make check`, in a copy so that nothing here changes."""
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder, "site")
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", ".lake", "__pycache__"))
        for name in ("build_content.py", "build_search.py", "finish.py", "check.py", "facts.py --check"):
            times = []
            for _ in range(10):
                start = time.perf_counter()
                subprocess.run([sys.executable, *f"tools/{name}".split()], cwd=copy, check=True, capture_output=True)
                times.append(1000 * (time.perf_counter() - start))
            yield f"tools/{name}", times


def main():
    """Print one line for each measurement."""
    print(f"load of the computer: {os.getloadavg()[0]:.1f} on {os.cpu_count()} processors")
    print("| What | Middle | Slowest of 20 |\n| :--- | ---: | ---: |")
    for source in (in_the_browser(), in_tools()):
        for what, times in source:
            print(f"| {what} | {statistics.median(times):.2f} ms | {statistics.quantiles(times, n=20)[-1]:.2f} ms |", flush=True)


if __name__ == "__main__":
    main()
