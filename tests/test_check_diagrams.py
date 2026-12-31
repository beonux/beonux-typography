"""scripts/check_diagrams.py: a diagram without a legend, or drawn with characters, is found."""

import contextlib
import importlib.util
import io
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_diagrams.py"
SPEC = importlib.util.spec_from_file_location("check_diagrams", SCRIPT)
diagrams = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(diagrams)
RIGHT = "```mermaid\n%%{init: {}}%%\nflowchart TB\n    A --> B\n```\n\nFigure 1. Two parts.\n\n**Legend:** none.\n\n**Terms & units:** none.\n"


class TestDiagrams(unittest.TestCase):
    """Pages with one fault each."""

    def test_a_diagram_with_its_words_passes(self) -> None:
        """All three lines stand below it."""
        self.assertEqual(diagrams.faults_in(RIGHT), [])

    def test_a_missing_legend_is_named(self) -> None:
        """The answer says which line is not there."""
        self.assertEqual(diagrams.faults_in(RIGHT.replace("Legend:", "")), ["diagram 1 lacks 'Legend:' below it"])

    def test_another_kind_and_a_dashed_line_are_named(self) -> None:
        """Both faults of one diagram are told."""
        wrong = RIGHT.replace("flowchart TB", "pie").replace("A --> B", "stroke-dasharray: 5")
        self.assertEqual(diagrams.faults_in(wrong), ["diagram 1 is not a kind the standard names", "diagram 1 has a dashed border"])

    def test_a_diagram_without_an_end_is_named(self) -> None:
        """Nothing after it is read as text."""
        self.assertEqual(diagrams.faults_in("```mermaid\nflowchart TB\n"), ["a diagram has no end"])

    def test_a_box_of_characters_is_named(self) -> None:
        """No reader aloud can say it."""
        self.assertEqual(diagrams.faults_in("+----+\n| a |\n+----+\n"), ["a box is drawn with characters; use Mermaid"])

    def test_a_fault_names_its_page(self) -> None:
        """The program ends with 1, and with 0 when all is right."""
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "docs" / "PAGE.md"
            page.parent.mkdir()
            for text, status, words in ((RIGHT, 0, "diagrams: 1 pages, no faults"), ("┌", 1, "docs/PAGE.md: a box is drawn")):
                page.write_text(text, encoding="utf-8")
                said = io.StringIO()
                with self.subTest(status), mock.patch.object(diagrams, "ROOT", Path(folder)), contextlib.redirect_stdout(said):
                    self.assertEqual(diagrams.main(), status)
                self.assertIn(words, said.getvalue())

    def test_the_pages_of_this_repository_pass(self) -> None:
        """The program itself, started as make starts it."""
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(end.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
