#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Check that every diagram follows DIAGRAM-STANDARD.md of the standards."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = ("flowchart TB", "flowchart LR", "sequenceDiagram", "stateDiagram-v2", "erDiagram", "xychart-beta")
BLOCK = re.compile(r"^```mermaid\n(.*?)^```\n(.*?)(?=^#|^```|\Z)", re.MULTILINE | re.DOTALL)
DRAWN = re.compile(r"[┌┐┘╔╗╚╝]|\+-{2,}\+")
FOLDERS = ("", "docs", "docs/adr", "proofs")


def faults_of_one(number: int, diagram: str, below: str) -> list[str]:
    """What is wrong with one diagram and the lines below it."""
    faults = []
    if not re.sub(r"\A%%\{.*\}%%\n", "", diagram).startswith(KINDS):
        faults.append(f"diagram {number} is not a kind the standard names")
    if "stroke-dasharray" in diagram:
        faults.append(f"diagram {number} has a dashed border")
    needed = (f"Figure {number}. ", "Legend:", "Terms & units:")
    return faults + [f"diagram {number} lacks '{part.strip()}' below it" for part in needed if part not in below]


def faults_in(text: str) -> list[str]:
    """What is wrong with the diagrams of one page."""
    blocks = BLOCK.findall(text)
    faults = [fault for number, block in enumerate(blocks, 1) for fault in faults_of_one(number, *block)]
    if text.count("```mermaid") != len(blocks):
        faults.append("a diagram has no end")
    if DRAWN.search(text):
        faults.append("a box is drawn with characters; use Mermaid")
    return faults


def main() -> int:
    """Read each page of the repository. The pages of the site itself have no diagrams."""
    pages = [page for folder in FOLDERS for page in sorted((ROOT / folder).glob("*.md"))]
    faults = [f"{page.relative_to(ROOT)}: {fault}" for page in pages for fault in faults_in(page.read_text(encoding="utf-8"))]
    print("\n".join(faults) or f"diagrams: {len(pages)} pages, no faults")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
