"""Deterministic checks on a draft script. No model call: these are rules, not taste."""

from __future__ import annotations

import re

from schemas import Script40

TARGET_SECONDS = 40.0
TOLERANCE = 0.25
MIN_SHOTS, MAX_SHOTS = 6, 9
MIN_SHOT_SECONDS = 2.0
# A calm storytelling voice reads about 2.3 words a second; leave room to breathe.
WORDS_PER_SECOND = 2.5
MAX_SPOKEN_WORDS = 90
MAX_MORALS = 3


def _words(text: str) -> int:
    return len(re.findall(r"[\w'’-]+", text))


def spoken_words(shot) -> int:
    return _words(shot.narration) + sum(_words(d.line) for d in shot.dialogue)


def check_script(script: Script40) -> list[str]:
    """Return a list of problems; an empty list means the script passes."""
    issues: list[str] = []
    shots = script.shots

    if not MIN_SHOTS <= len(shots) <= MAX_SHOTS:
        issues.append(f"Use {MIN_SHOTS} to {MAX_SHOTS} shots (found {len(shots)}).")
    if not shots:
        return issues

    if abs(shots[0].start) > TOLERANCE:
        issues.append(f"The first shot must start at 0s (starts at {shots[0].start}s).")
    if abs(shots[-1].end - TARGET_SECONDS) > TOLERANCE:
        issues.append(f"The last shot must end at exactly {TARGET_SECONDS:g}s (ends at {shots[-1].end}s).")

    for i, shot in enumerate(shots, start=1):
        length = shot.end - shot.start
        if length < MIN_SHOT_SECONDS:
            issues.append(f"Shot {i} lasts {length:.1f}s; every shot needs at least {MIN_SHOT_SECONDS:g}s.")
        if i > 1 and abs(shot.start - shots[i - 2].end) > TOLERANCE:
            issues.append(f"Shot {i} starts at {shot.start}s but shot {i - 1} ends at {shots[i - 2].end}s.")
        words = spoken_words(shot)
        if length > 0 and words > length * WORDS_PER_SECOND + 1:
            issues.append(
                f"Shot {i} has {words} spoken words in {length:.1f}s; cut to about "
                f"{int(length * WORDS_PER_SECOND)} words or lengthen the shot."
            )

    total_words = sum(spoken_words(s) for s in shots)
    if total_words > MAX_SPOKEN_WORDS:
        issues.append(f"{total_words} spoken words in total; keep it to {MAX_SPOKEN_WORDS} or fewer.")

    if len(script.morals) > MAX_MORALS:
        issues.append(f"At most {MAX_MORALS} morals (found {len(script.morals)}).")
    if not script.energy_moment.strip():
        issues.append("Name the shot where energy changes form instead of being lost.")
    if not script.end_card.strip().rstrip(".!").endswith("Enlumin"):
        issues.append("The end card must end with the word Enlumin.")

    return issues
