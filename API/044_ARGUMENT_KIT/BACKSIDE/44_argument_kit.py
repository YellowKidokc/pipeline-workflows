"""044_ARGUMENT_KIT: Fill Argument Kit v4.6 for a paper: definitions, clearing, Socratic path, objections, rhetoric, Lean, science, kill conditions.

ONE_MENU.bat 71

For each input paper, make one API call with PROMPT.md and write the model's
filled-in markdown as the station's prose output.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system"))
from engine.output import markdown_to_html, page  # noqa: E402
from engine.station import Context, ItemResult, Station  # noqa: E402

LABEL = "044_ARGUMENT_KIT"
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
        reply = ctx.cached("argument_kit", lambda: ctx.call_text("argument_kit", prompt))
        if not reply:
            ctx.errors.append("argument_kit returned no text")
            return None
        md = f"# Argument kit: {ctx.item.title}\n\n{reply.strip()}\n"
        html = page(f"Argument kit: {ctx.item.title}", markdown_to_html(md))
        return ItemResult({"argument_kit": reply}, html, None, md)

    return station.run(process, items)


if __name__ == "__main__":
    raise SystemExit(main())
