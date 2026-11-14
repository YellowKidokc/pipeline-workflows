"""Copy high-confidence dossier material into standard channels with hash receipts.

Sources are never deleted or modified. Different-content collisions are preserved
with a short source-hash suffix. FIS classifications remain proposals; this worker
only performs the explicitly requested copy-first staging operation.
"""
from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path
import shutil

from paper_dossier_intelligence import DEFAULT_OUTPUT, embedded_state, render, sha256

CHANNELS = {
    "writing": "10_WRITING/03_DRAFTS",
    "primary_source": "20_RESEARCH_DOSSIER/01_PRIMARY_SOURCES",
    "scholarship": "20_RESEARCH_DOSSIER/02_SCHOLARSHIP",
    "transcript": "20_RESEARCH_DOSSIER/03_TRANSCRIPTS",
    "speaker": "20_RESEARCH_DOSSIER/04_SPEAKERS_AND_CHANNELS",
    "quote": "20_RESEARCH_DOSSIER/05_QUOTES_AND_EXCERPTS",
    "prior_art": "20_RESEARCH_DOSSIER/06_PRIOR_ART",
    "claim_evidence": "30_CLAIMS_AND_EVIDENCE/03_EVIDENCE",
    "api_call": "40_API_CALLS",
    "formal_verification": "50_FORMAL_VERIFICATION",
    "review_objection": "60_REVIEW_AND_OBJECTIONS",
    "media_publication": ".data/MEDIA",
    "history": "90_HISTORY",
}
STANDARD_ROOTS = {"00_CONTROL", "01_INBOX", "10_WRITING", "20_RESEARCH_DOSSIER",
                  "30_CLAIMS_AND_EVIDENCE", "40_API_CALLS", "50_FORMAL_VERIFICATION",
                  "60_REVIEW_AND_OBJECTIONS", "70_MEDIA_AND_PUBLICATION", "90_HISTORY"}


def machinery_destination(path: Path) -> str:
    return {".html": ".data/HTML", ".htm": ".data/HTML", ".json": ".data/JSON",
            ".jsonl": ".data/JSON", ".csv": ".data/CSV", ".tsv": ".data/CSV"}.get(
                path.suffix.lower(), ".data/BUILD")


def target_for(source: Path, channel: str) -> str | None:
    if channel == "machinery":
        return machinery_destination(source)
    return CHANNELS.get(channel)


def already_standard(relative: Path) -> bool:
    if relative.parts and relative.parts[0] in STANDARD_ROOTS:
        return True
    return len(relative.parts) > 1 and relative.parts[0] == ".data" and relative.parts[1] in {
        "HTML", "JSON", "CSV", "BUILD", "MEDIA", "FORMAL", "MANIFESTS", "RECEIPTS", "SNAPSHOTS"
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--minimum-confidence", type=float, default=0.70)
    parser.add_argument("--apply", action="store_true", help="Perform verified copies; otherwise preview")
    args = parser.parse_args()
    state = embedded_state(args.html)
    if not state:
        parser.error("Build the dossier HTML first")
    receipts = []
    proposed = 0
    for paper in state["papers"]:
        root = Path(paper["path"])
        for item in paper["inventory"]:
            relative = Path(item["path"])
            if item["channel"] == "manuscript" or already_standard(relative):
                continue
            destination_folder = target_for(root / relative, item["channel"])
            if not destination_folder or float(item["confidence"]) < args.minimum_confidence:
                continue
            proposed += 1
            source = root / relative
            destination_dir = root / destination_folder
            destination = destination_dir / source.name
            source_hash = item["sha256"]
            status = "preview"
            if args.apply:
                destination_dir.mkdir(parents=True, exist_ok=True)
                if destination.exists():
                    if sha256(destination) == source_hash:
                        status = "already-present-identical"
                    else:
                        destination = destination.with_name(f"{destination.stem}__{source_hash[:8]}{destination.suffix}")
                if not destination.exists():
                    shutil.copy2(source, destination)
                    if sha256(destination) != source_hash:
                        destination.unlink(missing_ok=True)
                        raise RuntimeError(f"Hash verification failed for {destination}")
                    status = "copied-and-verified"
            receipts.append({"time": dt.datetime.now(dt.timezone.utc).isoformat(),
                             "source": str(source), "destination": str(destination),
                             "sha256": source_hash, "channel": item["channel"],
                             "confidence": item["confidence"], "status": status,
                             "source_retained": True})
        if args.apply:
            paper["copy_receipts"] = [*paper.get("copy_receipts", []),
                                      *[x for x in receipts if x["source"].startswith(str(root) + "\\")]]
    print(f"Proposals: {proposed}; apply={args.apply}")
    if args.apply:
        temporary = args.html.with_suffix(".tmp")
        temporary.write_text(render(state), encoding="utf-8")
        temporary.replace(args.html)
        print(f"Recorded {len(receipts)} copy receipts in {args.html}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

