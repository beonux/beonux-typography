"""scripts/check_versions.py: every file names the same version."""
import contextlib
import importlib.util
import io
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_versions.py"
SPEC = importlib.util.spec_from_file_location("check_versions", SCRIPT)
check_versions = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_versions)

RIGHT = {
    "README.md": "badge/source-v0.0.2-blue\n",
    "CHANGELOG.md": "## [0.0.2] - Unreleased\n",
    "CITATION.cff": "cff-version: 1.2.0\nversion: 0.0.2\n",
}


class TestVersions(unittest.TestCase):
    """What the check says about a folder."""

    def answer(self, *words, **files):
        """The exit status and the words of the check for these files."""
        said = io.StringIO()
        with tempfile.TemporaryDirectory() as folder:
            for name, text in {**RIGHT, **files}.items():
                Path(folder, name).write_text(text, encoding="utf-8")
            root = mock.patch.object(check_versions, "ROOT", Path(folder))
            call = mock.patch.object(sys, "argv", ["check_versions.py", *words])
            with root, call, contextlib.redirect_stdout(said):
                status = check_versions.main()
        return status, said.getvalue()

    def test_files_with_one_version_pass_the_check(self):
        """With and without a Cargo.toml, for a package and for a workspace."""
        self.assertEqual(self.answer(), (0, "versions: 3 files name 0.0.2\n"))
        for cargo in ('[package]\nversion = "0.0.2"\n', '[workspace.package]\nversion = "0.0.2"\n'):
            self.assertEqual(self.answer(**{"Cargo.toml": cargo})[0], 0)

    def test_each_file_with_another_version_is_told(self):
        """And one that names none."""
        files = {"Cargo.toml": '[package]\nversion = "0.0.3"\n', "README.md": "nothing\n"}
        said = (
            "README.md names no version\nCITATION.cff names 0.0.2, and Cargo.toml 0.0.3\n"
            "CHANGELOG.md begins with 0.0.2, and Cargo.toml says 0.0.3\n"
        )
        self.assertEqual(self.answer(**files), (1, said))

    def test_another_script_can_ask_for_the_version(self):
        """And gets nothing else."""
        self.assertEqual(self.answer("--print"), (0, "0.0.2\n"))

    def test_the_versions_here_pass_the_check(self):
        """Started as the gate starts it."""
        said = io.StringIO()
        words = mock.patch.object(sys, "argv", ["check_versions.py"])
        with words, contextlib.redirect_stdout(said), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(end.exception.code, 0, said.getvalue())


if __name__ == "__main__":
    unittest.main()
