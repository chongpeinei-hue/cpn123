"""Structured-output schemas for the 40-second story pipeline.

Claude fills these through structured outputs, so field descriptions double as
instructions. Limits such as "at most 3 morals" or "exactly 40 seconds" are
enforced in code by checks.py rather than in the JSON schema.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class PartBrief(BaseModel):
    """What one part of the novel is about, distilled for a 40-second video."""

    part_number: int
    title: str
    logline: str = Field(description="One sentence: what happens in this part.")
    civilization: str = Field(description="The civilization context, in one or two sentences.")
    psychology: str = Field(description="The human-psychology context, in one or two sentences.")
    cycle_and_energy: str = Field(
        description=(
            "How the Taoist cycle and the law that energy is never created or destroyed, "
            "only changed, show up in this part."
        )
    )
    morals: list[str] = Field(description="The part's morals, at most 3, one sentence each.")
    key_scenes: list[str] = Field(
        description="The 4 to 6 most filmable moments, in story order, each with a vivid visual."
    )
    key_line: str = Field(description="The single most quotable line of dialogue from the part.")


class DialogueLine(BaseModel):
    speaker: str = Field(description="Character name, e.g. Enlumin, Santubong, Sejinjang, Bayang.")
    line: str


class Shot(BaseModel):
    start: float = Field(description="Start time in seconds.")
    end: float = Field(description="End time in seconds.")
    visual: str = Field(
        description="Vivid shot description for a 9:16 frame: subject, setting, camera move, light, colour."
    )
    narration: str = Field(description="Voice-over spoken during this shot. Empty string if none.")
    dialogue: list[DialogueLine] = Field(description="Character lines spoken during this shot. May be empty.")
    on_screen_text: str = Field(description="Text shown on screen. Empty string if none.")
    sound: str = Field(description="Music and sound effects for this shot.")


class Script40(BaseModel):
    """A 40-second, 9:16 video script for one part."""

    part_number: int
    title: str
    hook: str = Field(description="What grabs the viewer in the first 3 seconds.")
    shots: list[Shot] = Field(description="6 to 9 shots, back to back, from 0 to exactly 40 seconds.")
    energy_moment: str = Field(
        description="Which shot shows energy changing form instead of being lost, and how."
    )
    morals: list[str] = Field(description="The morals this video carries, at most 3.")
    end_card: str = Field(description="The final card text. Must end with the word Enlumin.")
    caption: str = Field(description="Social media caption, one or two sentences.")
    hashtags: list[str]


class Review(BaseModel):
    """An editor's verdict on a draft script."""

    approved: bool = Field(description="True only if the script is ready to produce as written.")
    faithfulness: int = Field(description="1-5: does it tell this part of the novel accurately?")
    emotional_impact: int = Field(description="1-5: would a viewer feel something in 40 seconds?")
    clarity: int = Field(description="1-5: can a first-time viewer follow it without the novel?")
    principle: int = Field(
        description="1-5: is the energy law and the Mandate felt in the story, not just stated?"
    )
    fixes: list[str] = Field(description="Concrete changes to make. Empty if approved.")
