# ENLUMIN: 40-second stories

A LangGraph pipeline that turns each of the six parts of `../ENLUMIN_novel.md` into a 40-second, 9:16 video script, using Claude (`claude-opus-5-5`).

## The graph

```mermaid
graph TD;
    START([start]) --> load_part
    load_part --> brief
    brief --> write
    write --> check
    check -. rule problems .-> write
    check -. passes .-> review
    check -. out of drafts .-> export
    review -. fixes needed .-> write
    review -. approved .-> export
    export --> END([end])
```

| Node | Uses Claude? | What it does |
|---|---|---|
| `load_part` | No | Splits the novel into the series bible (the Mandate and the characters) and the six parts. The epilogue goes with Part 6. |
| `brief` | Yes | Distils the part into a logline, the three contexts (civilization, psychology, cycle and energy), up to 3 morals, the most filmable scenes and the key line. |
| `write` | Yes | Writes the script: 6 to 9 timed shots with visuals, narration, dialogue, on-screen text and sound, plus hook, energy moment, morals, end card, caption and hashtags. On a revision it gets the previous draft and every problem to fix. |
| `check` | No | Rule checks in code: exactly 0 to 40 seconds with no gaps, 6 to 9 shots of at least 2 seconds, at most 90 spoken words (about 2.5 a second per shot), at most 3 morals, an energy moment, and an end card ending with "Enlumin". |
| `review` | Yes | Claude as series editor scores faithfulness, impact, clarity and the energy principle, and either approves or lists fixes. |
| `export` | No | Writes `output/part_N.json` and `output/part_N.md`. |

Each part gets up to 3 drafts (`--max-drafts`). If a part still has problems after that, it is exported with status "needs attention" and the open problems listed.

Every Claude call uses structured outputs (Pydantic models in `schemas.py`), so the results are validated objects, not free text. Server-side refusal fallbacks are on: if the model declines a request, the API retries it on its default fallback model.

## Run it

```bash
pip install -r enlumin/story40/requirements.txt
```

Sign in to the Claude API (or set `ANTHROPIC_API_KEY` instead):

```bash
ant auth login
```

Generate all six parts:

```bash
python enlumin/story40/run.py --part all
```

Or just one part:

```bash
python enlumin/story40/run.py --part 3
```

Test the graph offline without any API call:

```bash
python enlumin/story40/run.py --part all --dry-run
```

Options: `--max-drafts N`, `--effort low|medium|high|xhigh|max` (default `high`), `--model`, `--novel PATH`, `--out DIR`.

## Output

- `output/part_N.md`: the script as a shot table, plus the three contexts, morals, caption and the editor's scores.
- `output/part_N.json`: the same data, for feeding into video or voice tools.
- `output/all_parts.md`: all six together, when you run `--part all`.

## Files

| File | Purpose |
|---|---|
| `run.py` | Command line entry point |
| `graph.py` | The LangGraph state, nodes, routing and prompts |
| `schemas.py` | Structured-output models: `PartBrief`, `Script40`, `Review` |
| `checks.py` | The timing and rule checks |
| `llm.py` | The Claude client, and the offline stand-in for `--dry-run` |
| `novel.py` | Splits the novel into bible and parts |
