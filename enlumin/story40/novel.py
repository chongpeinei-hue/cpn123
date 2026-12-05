"""Split ENLUMIN_novel.md into the series bible and its six parts."""

from __future__ import annotations

import re
from pathlib import Path

DEFAULT_NOVEL = Path(__file__).resolve().parent.parent / "ENLUMIN_novel.md"

_NUMBER_WORDS = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5, "SIX": 6}
_PART_HEADING = re.compile(r"^## PART (ONE|TWO|THREE|FOUR|FIVE|SIX):", re.MULTILINE)


def load_novel(path: Path = DEFAULT_NOVEL) -> tuple[str, dict[int, str]]:
    """Return (bible, parts).

    The bible is everything from the Mandate of Kayangan up to Part One
    (the Mandate and the character list). Parts maps 1-6 to each part's text;
    the epilogue is kept with Part Six, and the author's notes are dropped.
    """
    text = path.read_text(encoding="utf-8")

    headings = list(_PART_HEADING.finditer(text))
    if len(headings) != 6:
        raise ValueError(f"Expected 6 '## PART ...:' headings in {path}, found {len(headings)}")

    bible_start = text.find("## The Mandate of Kayangan")
    if bible_start == -1:
        raise ValueError(f"No '## The Mandate of Kayangan' section in {path}")
    bible = text[bible_start : headings[0].start()].strip()

    notes_start = text.find("## Author's notes")
    end_of_story = notes_start if notes_start != -1 else len(text)

    parts: dict[int, str] = {}
    for i, match in enumerate(headings):
        number = _NUMBER_WORDS[match.group(1)]
        stop = headings[i + 1].start() if i + 1 < len(headings) else end_of_story
        parts[number] = text[match.start() : stop].strip().rstrip("-").strip()
    return bible, parts
