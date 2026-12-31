"""Drive Chrome without a package: it takes its orders over two pipes, one JSON text after the other."""

import functools
import http.server
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHROME = next(filter(None, map(shutil.which, ("google-chrome-stable", "google-chrome", "chromium"))), None)
PICTURES = "https://cloudcdn.pro/"
FLAGS = "--headless=new --remote-debugging-pipe --no-first-run --no-default-browser-check --disable-background-networking --disable-sync"
# The scripts as they are written. The site serves them small, where a fault has no line.
SCRIPTS = {f"/{Path(name).name}": ROOT / name for name in ("_layouts/main.js", "_layouts/theme-init.js", "assets/docs-search.js", "assets/type-try.js")}


def as_written(name):
    """A page of the site that loads the scripts as they are written, so that each line counts."""
    page = (ROOT / f"public/{name}index.html").read_text(encoding="utf-8")
    page = re.sub(r'<script src="/(?:assets/)?([a-z-]+)\.\w+\.js"( defer)?[^>]*>', r'<script src="/\1.js"\2>', page)
    return re.sub(r"/assets/docs-search\.\w+\.js", "/docs-search.js", page)


class Site(http.server.SimpleHTTPRequestHandler):
    """The built site, with the scripts as they are written and the pages that a test adds."""

    extra: dict[str, tuple[int, str, str]] = {}
    stay = False
    stayed = 0
    slow_fonts = 0.0

    def do_GET(self):
        path = self.path.split("?")[0]
        if path.startswith("/fonts/"):
            time.sleep(self.slow_fonts)
        if path == "/favicon.ico" or self.stay and self.headers.get("Sec-Fetch-Mode") == "navigate":
            # No content. After a click the browser stays on its page, and the test can go on reading it.
            Site.stayed += path != "/favicon.ico"
            self.send_response(204)
            return self.end_headers()
        if path in SCRIPTS:
            return self.answer(200, "text/javascript", SCRIPTS[path].read_text(encoding="utf-8"))
        if path in self.extra:
            return self.answer(*self.extra[path])
        return super().do_GET()

    def answer(self, status, kind, text):
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *_):
        """Say nothing: a test speaks only when it fails."""


class Server(http.server.ThreadingHTTPServer):
    """A busy computer answers late: many connections can wait, and not only five."""

    request_queue_size = 128


class Browser:
    """One Chrome with one page, and what it has run of every script."""

    def __init__(self):
        self.server = Server(("127.0.0.1", 0), functools.partial(Site, directory=ROOT / "public"))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.home = f"http://127.0.0.1:{self.server.server_port}"
        self.folder, self.number, self.events, self.rest, self.ran = tempfile.mkdtemp(), 0, [], b"", {}
        hear, self.write = os.pipe()
        self.read, say = os.pipe()
        # Chrome reads its orders from file 3 and answers in file 4.
        line = f'exec "$0" {FLAGS} --user-data-dir="$1" about:blank 3<&{hear} 4>&{say} 2>/dev/null'
        self.process = subprocess.Popen(["bash", "-c", line, CHROME, self.folder], pass_fds=(hear, say))
        os.close(hear)
        os.close(say)
        self.session = None
        page = next(target for target in self.call("Target.getTargets")["targetInfos"] if target["type"] == "page")
        self.session = self.call("Target.attachToTarget", targetId=page["targetId"], flatten=True)["sessionId"]
        for part in ("Page", "Runtime", "Profiler", "Log", "Network"):
            self.call(f"{part}.enable")
        self.call("Page.setLifecycleEventsEnabled", enabled=True)
        self.call("Emulation.setTouchEmulationEnabled", enabled=True)
        self.call("Emulation.setFocusEmulationEnabled", enabled=True)
        self.call("Profiler.startPreciseCoverage", callCount=True, detailed=True)
        self.call("Browser.grantPermissions", permissions=["clipboardReadWrite", "clipboardSanitizedWrite"], origin=self.home)

    def close(self):
        """End Chrome and the server, and leave nothing behind."""
        self.process.terminate()
        self.process.wait()
        self.server.shutdown()
        self.server.server_close()
        os.close(self.read)
        os.close(self.write)
        shutil.rmtree(self.folder, ignore_errors=True)

    def message(self):
        """The next message of Chrome."""
        while b"\0" not in self.rest:
            piece = os.read(self.read, 1 << 20)
            if not piece:
                raise RuntimeError("Chrome has ended")
            self.rest += piece
        text, self.rest = self.rest.split(b"\0", 1)
        return json.loads(text)

    def call(self, method, **words):
        """Give one order and wait for its answer; keep what happens meanwhile."""
        self.number += 1
        order = {"id": self.number, "method": method, "params": words}
        if self.session:
            order["sessionId"] = self.session
        os.write(self.write, json.dumps(order).encode() + b"\0")
        while (got := self.message()).get("id") != self.number:
            self.events.append(got)
        if "error" in got:
            raise RuntimeError(f"{method}: {got['error']['message']}")
        return got["result"]

    def run(self, code):
        """What this JavaScript gives, after its promises."""
        got = self.call("Runtime.evaluate", expression=code, awaitPromise=True, returnByValue=True, userGesture=True)
        if "exceptionDetails" in got:
            raise AssertionError(got["exceptionDetails"]["exception"].get("description", code))
        return got["result"].get("value")

    def until(self, code, seconds=5):
        """Wait until this JavaScript is true."""
        end = time.monotonic() + seconds
        # An element would come back as an empty text, so the browser itself says yes or no.
        while not self.run(f"Promise.resolve({code}).then(Boolean)"):
            if time.monotonic() > end:
                raise AssertionError(f"Not true after {seconds} s: {code}")
            time.sleep(0.02)

    def open(self, path, width=1280, height=800, first=""):
        """Open a page of the site in a window of this size; `first` runs before the page."""
        self.collect()
        self.events.clear()
        self.call("Emulation.setDeviceMetricsOverride", width=width, height=height, deviceScaleFactor=1, mobile=False)
        early = self.call("Page.addScriptToEvaluateOnNewDocument", source=first)["identifier"]
        # The page before may still be loading. Only what this load says counts.
        load = self.call("Page.navigate", url=self.home + path)["loaderId"]
        while not self.at(load, "load"):
            self.events.append(self.message())
        del self.events[: self.at(load, "init")]
        self.call("Page.removeScriptToEvaluateOnNewDocument", identifier=early)

    def at(self, load, step):
        """Behind the message that says that this load has come to this step; 0 if there is none."""
        for number, event in enumerate(self.events, 1):
            if event.get("method") == "Page.lifecycleEvent" and (event["params"]["loaderId"], event["params"]["name"]) == (load, step):
                return number
        return 0

    def quiet(self, seconds=5):
        """Wait until everything that this page asked for has come or failed."""
        end = time.monotonic() + seconds
        while True:
            # Two pictures of the screen: by then the page has asked for what is near.
            self.run("new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))")
            open_now = {}
            for event in self.events:
                kind, said = event.get("method"), event.get("params", {})
                if kind == "Network.requestWillBeSent":
                    open_now[said["requestId"]] = said["request"]["url"]
                # A film goes on coming while it plays; its first answer says whether it is there.
                elif kind in ("Network.loadingFinished", "Network.loadingFailed") or kind == "Network.responseReceived" and said["type"] == "Media":
                    open_now.pop(said["requestId"], None)
            if not open_now:
                return
            if time.monotonic() > end:
                raise AssertionError(f"Still coming after {seconds} s: {sorted(open_now.values())}")

    def faults(self):
        """What the page complained about. A picture that is not online yet belongs to `make live-pictures`, which stops the site."""
        said = [e["params"]["exceptionDetails"]["exception"].get("description", "") for e in self.events if e.get("method") == "Runtime.exceptionThrown"]
        logged = [e["params"]["entry"] for e in self.events if e.get("method") == "Log.entryAdded"]
        return said + [f"{one['text']} {one.get('url', '')}" for one in logged if one["level"] == "error" and not one.get("url", "").startswith(PICTURES)]

    def key(self, name, code=0, modifiers=0, text=""):
        """Press a key and let it go."""
        for kind in ("keyDown", "keyUp"):
            self.call("Input.dispatchKeyEvent", type=kind, key=name, windowsVirtualKeyCode=code, modifiers=modifiers, text=text if kind == "keyDown" else "")

    def touch(self, selector):
        """Touch the middle of an element with a finger."""
        x, y = self.run(f"(e => {{ e.scrollIntoView({{block: 'center'}}); const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2] }})(document.querySelector({json.dumps(selector)}))")
        self.call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}])
        self.call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])

    def collect(self):
        """Add what has run since the last time."""
        for script in self.call("Profiler.takePreciseCoverage")["result"]:
            path = "/" + script["url"].rpartition("/")[2]
            if path not in SCRIPTS or not script["url"].startswith(self.home):
                continue
            size = len(SCRIPTS[path].read_text(encoding="utf-8"))
            now = [False] * size
            # An outer range comes before the ranges inside it, so the last word on a letter is the right one.
            for part in sorted((r for f in script["functions"] for r in f["ranges"]), key=lambda r: (r["startOffset"], -r["endOffset"])):
                now[part["startOffset"] : part["endOffset"]] = [part["count"] > 0] * (part["endOffset"] - part["startOffset"])
            before = self.ran.setdefault(path, [False] * size)
            self.ran[path] = [a or b for a, b in zip(before, now)]

    def never_run(self):
        """For each script, the lines with a part that never ran, and how many lines have code."""
        self.collect()
        found = {}
        for path, source in SCRIPTS.items():
            text, ran = source.read_text(encoding="utf-8"), self.ran.get(path)
            at, lines, left = 0, 0, []
            for number, line in enumerate(text.splitlines(keepends=True), 1):
                marks = [ran[at + k] if ran else False for k, letter in enumerate(line) if letter not in " \t\n{}();,"]
                lines += bool(marks)
                if not all(marks):
                    left.append(number)
                at += len(line)
            found[path] = (left, lines)
        return found
