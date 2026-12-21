"""Prüft alle relativen Links in den Markdown-Dateien des Kurses.

Aufruf: python scripts/pruefe_links.py
Beendet sich mit Code 1, wenn ein Link auf eine fehlende Datei zeigt.
"""

import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)\)")


def main() -> int:
    fehler = []
    dateien = sorted(WURZEL.rglob("*.md"))
    for datei in dateien:
        if ".git" in datei.parts:
            continue
        text = datei.read_text(encoding="utf-8")
        for ziel in LINK.findall(text):
            if re.match(r"^[a-z]+:", ziel) or ziel.startswith("#"):
                continue
            pfad = (datei.parent / ziel.split("#", 1)[0]).resolve()
            if not pfad.exists():
                fehler.append(f"{datei.relative_to(WURZEL)}: {ziel}")
    for zeile in fehler:
        print("Fehlt:", zeile)
    print(f"{len(dateien)} Dateien geprüft, {len(fehler)} kaputte Links.")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
