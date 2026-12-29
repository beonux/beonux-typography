#!/usr/bin/env python3
"""Put the fonts for a computer into one ZIP, each with its licence. The same files always give the same ZIP."""

import sys
import zipfile
from pathlib import Path

FONTS = Path(__file__).resolve().parent.parent / "public/fonts"
PARTS = {
    "Beonux Display": ("beonux-display*.ttf", "OFL-Beonux-Sans.txt"),
    "Beonux Sans": ("beonux-sans*.ttf", "OFL-Beonux-Sans.txt"),
    "Beonux Sans Mono": ("BeonuxSansMono-*.ttf", "OFL-Beonux-Sans-Mono.txt"),
    "Beonux Serif": ("beonux-serif*.ttf", "OFL-Beonux-Serif.txt"),
}
README = """The Beonux fonts for your computer

Open a font file and choose Install. The licence is in each folder.
You may use, change and share these fonts under the SIL Open Font License 1.1.
https://typography.beonux.com/

Les polices Beonux pour votre ordinateur

Ouvrez un fichier et choisissez Installer. La licence est dans chaque dossier.
Vous pouvez utiliser, modifier et partager ces polices sous la licence SIL Open Font License 1.1.
https://typography.beonux.com/fr/
"""


def add(pack, name, data):
    """Without the hour of the build, which would make every ZIP a different one."""
    entry = zipfile.ZipInfo(f"Beonux Fonts/{name}", (2026, 1, 1, 0, 0, 0))
    entry.external_attr = 0o644 << 16
    pack.writestr(entry, data, zipfile.ZIP_DEFLATED, 9)


def main():
    with zipfile.ZipFile(FONTS / "beonux-fonts.zip", "w") as pack:
        add(pack, "README.txt", README)
        for part, (pattern, licence) in PARTS.items():
            files = sorted((FONTS / "ttf").glob(pattern))
            if not files:
                sys.exit(f"no font files for {part}")
            for file in files:
                add(pack, f"{part}/{file.name}", file.read_bytes())
            add(pack, f"{part}/OFL.txt", (FONTS / licence).read_bytes())


if __name__ == "__main__":
    main()
