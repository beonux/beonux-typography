"""scripts/check_links.py: a link leads to a file, a heading or a line that is there."""
import contextlib
import importlib.util
import io
import runpy
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_links.py"
SPEC = importlib.util.spec_from_file_location("check_links", SCRIPT)
check_links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_links)

PAGE = """# One page
[a](b.md) [b](/b.md#two-words) [c](#one-page) [d](code.rs#L2) [e](mailto:x@example.com) [f](#mark)
<a id="mark"></a> [again](b.md#same-1) [folder](sub)
`[left](alone.md)`
```sh
[left](alone.md)
```
[g](lost.md)
[h](b.md#lost)
[i](code.rs#L3)
<https://example.com/good> [j](https://example.com/lost)
[k]: https://example.com/shut
"""
FILES = {
    "a.md": PAGE,
    "b.md": "## Two *words*\n## Same\n## Same\n",
    "code.rs": "one\ntwo\n",
    "sub/c.md": "[up](../a.md)\n",
    "made/d.md": "[address](/of/the/site)\n",
}
BROKEN = """a.md:8: lost.md is not in the repository
a.md:9: b.md#lost has no such heading
a.md:10: code.rs#L3 has 2 lines
"""


def answer_outside(request, timeout):
    """What the network says: one page is there, one is not, one asks who we are."""
    code = {"good": 0, "lost": 404, "shut": 403}[request.full_url.rsplit("/", 1)[1]]
    if code:
        raise urllib.error.HTTPError(request.full_url, code, "", {}, io.BytesIO())
    return contextlib.nullcontext()


class TestLinks(unittest.TestCase):
    """What the check says about a folder."""

    def answer(self, *words, files=FILES, git=True):
        """The exit status and the words of the check for these files."""
        said = io.StringIO()
        with tempfile.TemporaryDirectory() as folder:
            for name, text in files.items():
                path = Path(folder, name)
                path.parent.mkdir(exist_ok=True)
                path.write_text(text, encoding="utf-8")
            if git:
                subprocess.run(["git", "init", "-q", folder], check=True)
            call = ["check_links.py", "--root", folder, *words]
            with mock.patch.object(sys, "argv", call), contextlib.redirect_stdout(said):
                status = check_links.main()
        return status, said.getvalue()

    def test_each_broken_link_is_told_with_its_place(self):
        """And what stands in code, or behind --except, is left alone."""
        last = "links: 15 in 3 pages, 3 outside (not asked for), 3 broken\n"
        self.assertEqual(self.answer("--except", "made"), (1, BROKEN + last))

    def test_a_folder_that_git_does_not_know_is_read_as_it_is(self):
        """As in an unpacked archive."""
        with mock.patch.object(check_links.subprocess, "run", side_effect=OSError):
            status, said = self.answer("--except", "a.md", git=False)
        self.assertEqual((status, said[:42]), (1, "made/d.md:1: /of/the/site is not in the re"))

    def test_outside_links_are_asked_for_on_request(self):
        """An address that asks who we are is unknown, not broken."""
        with mock.patch.object(check_links.urllib.request, "urlopen", answer_outside):
            said = self.answer("--network", files={"a.md": PAGE.split("[i]")[1]})[1]
        self.assertIn("unknown: https://example.com/shut answers 403\n", said)
        self.assertIn("https://example.com/lost answers 404\n", said)
        self.assertIn("3 outside (asked for), 1 broken\n", said)

    def test_an_address_that_nobody_answers_is_broken(self):
        """Such as one of a server that is gone."""
        with mock.patch.object(check_links.urllib.request, "urlopen", side_effect=OSError("gone")):
            self.assertEqual(check_links.ask_outside("https://example.com/"), "cannot be reached: gone")

    def test_the_links_here_pass_the_check(self):
        """Started as the gate starts it."""
        said = io.StringIO()
        words = mock.patch.object(sys, "argv", ["check_links.py", "--except", "pages"])
        with words, contextlib.redirect_stdout(said), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(end.exception.code, 0, said.getvalue())


if __name__ == "__main__":
    unittest.main()
