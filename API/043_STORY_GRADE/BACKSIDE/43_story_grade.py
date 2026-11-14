"""043_STORY_GRADE: Grade a paper for narrative quality: 8 sections x /5, total /40, verdict, fixes (Story Station v2 rubric).

ONE_MENU.bat 70

For each input paper, make one API call with PROMPT.md and write the model's
filled-in markdown as the station's prose output.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system"))
from engine.output import markdown_to_html, page  # noqa: E402
from engine.station import Context, ItemResult, Station  # noqa: E402

LABEL = "043_STORY_GRADE"
HERE = Path(__file__).resolve().parent


def main() -> int:
    station = Station(LABEL, prompt_files=["PROMPT.md"])
    items = station.items()
    if station.args.dry_run or not items:
        return station.run(lambda ctx: None, items)

    prompt_template = (HERE / "PROMPT.md").read_text(encoding="utf-8")

    def process(ctx: Context):
        text = ctx.text
        ctx.step(f"paper: {len(text):,} characters")
        prompt = prompt_template.replace("{SOURCE_PAPER}", text)
        reply = ctx.cached("story_grade", lambda: ctx.call_text("story_grade", prompt))
        if not reply:
            ctx.errors.append("story_grade returned no text")
            return None
        md = f"# Story grade: {ctx.item.title}\n\n{reply.strip()}\n"
        html = page(f"Story grade: {ctx.item.title}", markdown_to_html(md))
        return ItemResult({"story_grade": reply}, html, None, md)

    return station.run(process, items)


if __name__ == "__main__":
    raise SystemExit(main())
