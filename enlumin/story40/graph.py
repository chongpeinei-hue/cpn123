"""LangGraph pipeline: one part of the novel in, one 40-second script out.

    load_part -> brief -> write -> check --(rule problems)--> write
                                     |
                                     +--(passes)--> review --(fixes)--> write
                                                       |
                                                       +--(approved)--> export

`check` is plain code (timing, word budget, morals, end card). `review` is
Claude acting as an editor. Each loop back to `write` carries the problems, so
the next draft fixes them. After `max_drafts` drafts the best effort is
exported and marked "needs attention".
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from checks import MAX_SPOKEN_WORDS, TARGET_SECONDS, check_script, spoken_words
from llm import LLM
from novel import load_novel
from schemas import PartBrief, Review, Script40


class StoryState(TypedDict, total=False):
    part_number: int
    bible: str
    part_text: str
    brief: PartBrief
    script: Script40
    issues: list[str]
    review: Review
    drafts: int
    max_drafts: int
    status: str
    output_files: list[str]


SYSTEM_TEMPLATE = """You are the head writer of ENLUMIN, a series of 40-second vertical (9:16) story videos \
adapted from a six-part novel inspired by the Sarawak legend of Puteri Santubong and Puteri Sejinjang.

Every video must honour the series' three threads:
1. Civilization: how people build, trade and trust, and how civilizations rise and return.
2. Human psychology: jealousy, bullying, exclusion, disappointment, and the tools that answer them \
(naming feelings, checking the source, pausing, perspective-taking, repair).
3. The cycle of life: the Taoist cycle (yin and yang, the five phases feeding or destroying each other) \
and the core law of the Mandate: energy is never created or destroyed, only changed. The story should \
show energy changing form, not only say it.

Rules for every script:
- Exactly 40 seconds, 6 to 9 shots, back to back from 0s to 40s, each at least 2 seconds.
- At most {max_words} spoken words in total (narration plus dialogue), at about 2.3 words a second. \
Leave silence for the visuals.
- Hook the viewer in the first 3 seconds.
- Use the characters' own voices in dialogue; keep their names and the legend's places \
(Santubong, Sejinjang, Serapi, the belidak, the antan, the islands Kerak, Satang, Talang-Talang and Lakir).
- At most 3 morals, shown through the story, not lectured.
- Treat the legend and Sarawak culture with respect.
- End on a card whose text ends with the word Enlumin. The series line is \
"Understand the place. Understand yourself. Enlumin."

The series bible follows.

{bible}"""


def build_graph(llm: LLM, novel_path: Path, out_dir: Path):
    bible, parts = load_novel(novel_path)
    system = SYSTEM_TEMPLATE.format(bible=bible, max_words=MAX_SPOKEN_WORDS)

    def load_part(state: StoryState) -> StoryState:
        number = state["part_number"]
        if number not in parts:
            raise ValueError(f"Part {number} not found; the novel has parts {sorted(parts)}.")
        return {"bible": bible, "part_text": parts[number], "drafts": 0, "issues": []}

    def brief(state: StoryState) -> StoryState:
        user = (
            f"Here is Part {state['part_number']} of the novel.\n\n<part>\n{state['part_text']}\n</part>\n\n"
            "Distil it into a brief for a 40-second video. Use the part's own three contexts and morals "
            "where it states them. Pick the most filmable moments."
        )
        result = llm.structured(system, user, PartBrief)
        result.part_number = state["part_number"]
        return {"brief": result}

    def write(state: StoryState) -> StoryState:
        number = state["part_number"]
        sections = [
            f"Write the 40-second script for Part {number}.",
            f"<brief>\n{state['brief'].model_dump_json(indent=2)}\n</brief>",
            f"<part>\n{state['part_text']}\n</part>",
        ]
        if "script" in state:
            feedback = list(state.get("issues", []))
            review = state.get("review")
            if review is not None and not review.approved:
                feedback += review.fixes
            sections.append(f"<previous_draft>\n{state['script'].model_dump_json(indent=2)}\n</previous_draft>")
            sections.append(
                "Revise the previous draft. Fix every problem below and keep what already works:\n"
                + "\n".join(f"- {f}" for f in feedback)
            )
        result = llm.structured(system, "\n\n".join(sections), Script40)
        result.part_number = number
        # A new draft invalidates the old review.
        return {"script": result, "drafts": state.get("drafts", 0) + 1, "review": None}

    def check(state: StoryState) -> StoryState:
        return {"issues": check_script(state["script"])}

    def review(state: StoryState) -> StoryState:
        user = (
            f"You are now the series editor. Review this draft for Part {state['part_number']} against "
            "the part and the series rules. Approve it only if it is ready to film as written; otherwise "
            "list concrete fixes.\n\n"
            f"<part>\n{state['part_text']}\n</part>\n\n"
            f"<draft>\n{state['script'].model_dump_json(indent=2)}\n</draft>"
        )
        return {"review": llm.structured(system, user, Review)}

    def export(state: StoryState) -> StoryState:
        number = state["part_number"]
        script, review_ = state["script"], state.get("review")
        ok = not state.get("issues") and review_ is not None and review_.approved
        status = "approved" if ok else "needs attention"

        out_dir.mkdir(parents=True, exist_ok=True)
        json_path = out_dir / f"part_{number}.json"
        md_path = out_dir / f"part_{number}.md"
        json_path.write_text(
            json.dumps(
                {
                    "status": status,
                    "drafts": state["drafts"],
                    "open_issues": state.get("issues", []),
                    "brief": state["brief"].model_dump(),
                    "script": script.model_dump(),
                    "review": review_.model_dump() if review_ else None,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        md_path.write_text(render_markdown(script, state["brief"], review_, status, state), encoding="utf-8")
        return {"status": status, "output_files": [str(json_path), str(md_path)]}

    def after_check(state: StoryState) -> str:
        if not state["issues"]:
            return "review"
        return "write" if state["drafts"] < state["max_drafts"] else "export"

    def after_review(state: StoryState) -> str:
        if state["review"].approved:
            return "export"
        return "write" if state["drafts"] < state["max_drafts"] else "export"

    graph = StateGraph(StoryState)
    graph.add_node("load_part", load_part)
    graph.add_node("brief", brief)
    graph.add_node("write", write)
    graph.add_node("check", check)
    graph.add_node("review", review)
    graph.add_node("export", export)

    graph.add_edge(START, "load_part")
    graph.add_edge("load_part", "brief")
    graph.add_edge("brief", "write")
    graph.add_edge("write", "check")
    graph.add_conditional_edges("check", after_check, {"review": "review", "write": "write", "export": "export"})
    graph.add_conditional_edges("review", after_review, {"write": "write", "export": "export"})
    graph.add_edge("export", END)
    return graph.compile()


def render_markdown(script: Script40, brief: PartBrief, review: Review | None, status: str, state) -> str:
    lines = [
        f"# Part {script.part_number}: {script.title}",
        "",
        f"**Status:** {status} · **Drafts:** {state['drafts']} · "
        f"**Length:** {script.shots[-1].end:g}s of {TARGET_SECONDS:g}s · "
        f"**Spoken words:** {sum(spoken_words(s) for s in script.shots)}",
        "",
        f"**Hook:** {script.hook}",
        "",
        "| Time | Visual | Narration and dialogue | On screen | Sound |",
        "|---|---|---|---|---|",
    ]
    for s in script.shots:
        spoken = []
        if s.narration:
            spoken.append(f"*VO:* {s.narration}")
        spoken += [f"**{d.speaker}:** {d.line}" for d in s.dialogue]
        cells = [
            f"{s.start:g}–{s.end:g}s",
            s.visual,
            "<br>".join(spoken),
            s.on_screen_text,
            s.sound,
        ]
        lines.append("| " + " | ".join(c.replace("|", "/").replace("\n", " ") for c in cells) + " |")
    lines += [
        "",
        f"**End card:** {script.end_card}",
        "",
        f"**Energy moment:** {script.energy_moment}",
        "",
        "## Three contexts",
        f"- **Civilization:** {brief.civilization}",
        f"- **Psychology:** {brief.psychology}",
        f"- **Cycle and energy:** {brief.cycle_and_energy}",
        "",
        "## Morals",
        *[f"{i}. {m}" for i, m in enumerate(script.morals, start=1)],
        "",
        f"**Caption:** {script.caption}",
        "",
        f"**Hashtags:** {' '.join(script.hashtags)}",
    ]
    if state.get("issues"):
        lines += ["", "## Open rule problems", *[f"- {i}" for i in state["issues"]]]
    if review is not None:
        lines += [
            "",
            "## Editor's review",
            f"Faithfulness {review.faithfulness}/5 · Impact {review.emotional_impact}/5 · "
            f"Clarity {review.clarity}/5 · Principle {review.principle}/5",
            *[f"- {f}" for f in review.fixes],
        ]
    return "\n".join(lines) + "\n"
