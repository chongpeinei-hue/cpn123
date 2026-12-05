"""Generate 40-second ENLUMIN story scripts from the novel.

    python enlumin/story40/run.py --part all
    python enlumin/story40/run.py --part 3
    python enlumin/story40/run.py --part all --dry-run   # no API call
"""

from __future__ import annotations

import argparse
from pathlib import Path

from graph import build_graph
from llm import MODEL, ClaudeLLM, FakeLLM
from novel import DEFAULT_NOVEL

HERE = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--part", default="all", help="1-6, or 'all' (default).")
    parser.add_argument("--novel", type=Path, default=DEFAULT_NOVEL)
    parser.add_argument("--out", type=Path, default=HERE / "output")
    parser.add_argument("--max-drafts", type=int, default=3, help="Drafts per part before giving up (default 3).")
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    parser.add_argument("--dry-run", action="store_true", help="Use an offline stand-in instead of Claude.")
    args = parser.parse_args()

    numbers = list(range(1, 7)) if args.part == "all" else [int(args.part)]
    llm = FakeLLM() if args.dry_run else ClaudeLLM(model=args.model, effort=args.effort)
    app = build_graph(llm, args.novel, args.out)

    combined = []
    for number in numbers:
        if args.dry_run:
            llm.drafts = 0
        print(f"Part {number}: writing...", flush=True)
        final = app.invoke({"part_number": number, "max_drafts": args.max_drafts})
        print(f"Part {number}: {final['status']} after {final['drafts']} draft(s) -> {final['output_files'][1]}")
        combined.append(Path(final["output_files"][1]).read_text(encoding="utf-8"))

    if len(numbers) > 1:
        all_path = args.out / "all_parts.md"
        all_path.write_text("\n---\n\n".join(combined), encoding="utf-8")
        print(f"All parts: {all_path}")


if __name__ == "__main__":
    main()
