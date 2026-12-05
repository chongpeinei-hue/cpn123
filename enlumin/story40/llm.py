"""Model clients: Claude for real runs, and an offline stand-in for --dry-run."""

from __future__ import annotations

from typing import Protocol, TypeVar

import anthropic
from pydantic import BaseModel

from schemas import DialogueLine, PartBrief, Review, Script40, Shot

T = TypeVar("T", bound=BaseModel)

MODEL = "claude-opus-5-5"


class LLM(Protocol):
    def structured(self, system: str, user: str, schema: type[T]) -> T: ...


class ClaudeLLM:
    """Calls Claude with structured outputs and returns a validated Pydantic object.

    The system prompt (series bible) is marked for prompt caching so the six
    parts and every revision reuse it. Server-side refusal fallbacks are on:
    if the model declines, the API retries on its default fallback model.
    """

    def __init__(self, model: str = MODEL, effort: str = "high"):
        # Reads ANTHROPIC_API_KEY, or an `ant auth login` profile.
        self.client = anthropic.Anthropic()
        self.model = model
        self.effort = effort

    def structured(self, system: str, user: str, schema: type[T]) -> T:
        response = self.client.beta.messages.parse(
            model=self.model,
            max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            output_config={"effort": self.effort},
            system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": user}],
            output_format=schema,
        )
        if response.stop_reason == "refusal":
            details = response.stop_details
            raise RuntimeError(
                f"Claude declined ({details.category if details else 'no category'}): "
                f"{details.explanation if details else ''}"
            )
        if response.stop_reason == "max_tokens":
            raise RuntimeError("Output hit max_tokens before the JSON was complete.")
        if response.parsed_output is None:
            raise RuntimeError(f"No structured output returned (stop_reason={response.stop_reason}).")
        return response.parsed_output


class FakeLLM:
    """Offline stand-in that exercises the whole graph without an API call.

    Its first script draft is deliberately 2 seconds short, so a dry run also
    walks the check -> revise loop once.
    """

    def __init__(self) -> None:
        self.drafts = 0

    def structured(self, system: str, user: str, schema: type[T]) -> T:
        if schema is PartBrief:
            return PartBrief(
                part_number=0,
                title="(dry run)",
                logline="Dry-run logline.",
                civilization="Dry-run civilization context.",
                psychology="Dry-run psychology context.",
                cycle_and_energy="Energy changes form; nothing is lost.",
                morals=["Dry-run moral."],
                key_scenes=["Scene one.", "Scene two."],
                key_line="You can stay. But you don't steer.",
            )
        if schema is Script40:
            self.drafts += 1
            end = 38.0 if self.drafts == 1 else 40.0
            times = [0, 3, 9, 15, 21, 28, 34, end]
            shots = [
                Shot(
                    start=times[i],
                    end=times[i + 1],
                    visual=f"Dry-run shot {i + 1}.",
                    narration="A short line of narration." if i % 2 == 0 else "",
                    dialogue=[DialogueLine(speaker="Enlumin", line="Nothing is lost.")] if i % 2 else [],
                    on_screen_text="",
                    sound="Soft gamelan and sea.",
                )
                for i in range(len(times) - 1)
            ]
            return Script40(
                part_number=0,
                title="(dry run)",
                hook="A light falls from the sky.",
                shots=shots,
                energy_moment="Shot 4: the fall becomes heat, the heat moves the river.",
                morals=["Dry-run moral."],
                end_card="Understand the place. Understand yourself. Enlumin.",
                caption="Dry-run caption.",
                hashtags=["#Enlumin"],
            )
        if schema is Review:
            return Review(
                approved=True, faithfulness=5, emotional_impact=5, clarity=5, principle=5, fixes=[]
            )
        raise TypeError(f"FakeLLM has no canned answer for {schema.__name__}")
