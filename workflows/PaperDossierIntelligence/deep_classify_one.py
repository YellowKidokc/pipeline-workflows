"""Manually Deep-classify one file and store the proposal in the HTML YAML."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))

try:
    import yaml
except ImportError as exc:
    raise SystemExit("PyYAML is required for the manual Deep classifier") from exc

from API._system.engine.llm import call, receipt  # noqa: E402
from paper_dossier_intelligence import DEFAULT_OUTPUT, embedded_state, render, sha256  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--html", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--provider", default="deepseek")
    parser.add_argument("--model", default="deepseek-chat")
    args = parser.parse_args()
    source = args.file.resolve()
    if not source.is_file():
        parser.error("File does not exist")
    state = embedded_state(args.html)
    if not state:
        parser.error("Build the dossier HTML before running a Deep classification")
    paper = next((p for p in state["papers"] if source.is_relative_to(Path(p["path"]))), None)
    if paper is None:
        parser.error("File must be inside one of the registered paper folders")
    prompt = (HERE / "deep_classification_prompt.md").read_text(encoding="utf-8")
    content = source.read_text(encoding="utf-8-sig", errors="replace")[:60000]
    user = json.dumps({"path": str(source), "sha256": sha256(source),
                       "paper_id": paper["folder"], "content": content}, ensure_ascii=False)
    result = call([{"role": "system", "content": prompt}, {"role": "user", "content": user}],
                  provider=args.provider, model=args.model, max_tokens=2600,
                  task="paper-dossier-deep-classification", station="PaperDossierIntelligence")
    if not result.ok:
        raise SystemExit(f"Deep classification failed: {result.error}")
    raw = result.text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0]
    parsed = yaml.safe_load(raw)
    if not isinstance(parsed, dict) or parsed.get("schema") != "paper-dossier-classification/v1":
        raise SystemExit("Model response did not satisfy the classification schema")
    entry = {"recorded_at": result.started_at, "file": str(source), "sha256": sha256(source),
             "proposal": parsed, "api_receipt": receipt(result, source=str(source))}
    records = [x for x in paper.get("deep_classifications", []) if x.get("file") != str(source)]
    records.append(entry)
    paper["deep_classifications"] = records
    recommendation = parsed.get("canon_review", {}).get("recommendation")
    if recommendation == "review":
        paper.setdefault("canon_review", []).append({"file": str(source), "source": "deep-classification",
                                                      "status": "candidate-review-only"})
    temporary = args.html.with_suffix(".tmp")
    temporary.write_text(render(state), encoding="utf-8")
    temporary.replace(args.html)
    print(f"Recorded Deep proposal in {args.html}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

