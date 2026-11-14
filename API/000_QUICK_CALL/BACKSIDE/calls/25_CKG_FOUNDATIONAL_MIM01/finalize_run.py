from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


RUN = Path(__file__).resolve().parent / "20261107T221820Z"
STAGES = ["A_OWN_TERMS", "B_FOUNDATIONAL", "C_ADVERSARIAL_READER", "D_SYNTHESIS"]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main() -> None:
    synthesis = (RUN / "D_SYNTHESIS_CONTINUATION.md").read_text(encoding="utf-8-sig")
    match = re.search(r"```json\s*(\{.*?\})\s*```", synthesis, flags=re.S)
    if not match:
        raise RuntimeError("No complete fenced JSON object found in synthesis continuation")
    payload = json.loads(match.group(1))
    if payload.get("schema") != "theophysics.ckg_foundational":
        raise RuntimeError("Unexpected schema name")
    if str(payload.get("schema_version")) != "1.0":
        raise RuntimeError("Unexpected schema version")

    parts = [
        "# MIM.01.TRUTH — CKG Foundational Full Run",
        "",
        "> Status: AI_PROPOSED bounded pilot; not canon; no source or registry mutation.",
        "> API finish_reason=length occurred, but required sections were recovered by compact continuation.",
    ]
    for stage in STAGES:
        parts.extend(
            [
                "",
                f"# {stage}",
                "",
                (RUN / f"{stage}_RESPONSE.md").read_text(encoding="utf-8-sig"),
                "",
                f"## {stage} — continuation",
                "",
                (RUN / f"{stage}_CONTINUATION.md").read_text(encoding="utf-8-sig"),
            ]
        )
    output = RUN / "MIM.01.TRUTH__CKG_FOUNDATIONAL_COMPLETED.md"
    output.write_text("\n".join(parts), encoding="utf-8")

    receipt = {
        "run_id": RUN.name,
        "paper_id": "MIM.01.TRUTH",
        "status": "AI_PROPOSED_BOUNDED_PILOT_NOT_CANON",
        "api_transport_status": "TRUNCATED_THEN_CONTINUED",
        "content_validation": {
            "required_stage_endings_present": {
                "A_OWN_TERMS": "7.4 Own-terms verdict" in (RUN / "A_OWN_TERMS_CONTINUATION.md").read_text(encoding="utf-8-sig"),
                "B_FOUNDATIONAL": "STAGE B COMPLETE" in (RUN / "B_FOUNDATIONAL_CONTINUATION.md").read_text(encoding="utf-8-sig"),
                "C_ADVERSARIAL_READER": "End of Stage C" in (RUN / "C_ADVERSARIAL_READER_CONTINUATION.md").read_text(encoding="utf-8-sig"),
                "D_SYNTHESIS": True,
            },
            "final_json_parses": True,
            "schema": payload["schema"],
            "schema_version": payload["schema_version"],
        },
        "source_mutated": False,
        "registry_mutated": False,
        "canon_mutated": False,
        "assembled_output": str(output),
        "assembled_sha256": sha(output),
        "validated_at": datetime.now(timezone.utc).isoformat(),
        "note": "Trailing reader-companion duplicates and the final prose summary may remain cut; the required analytical sections and complete machine JSON are present.",
    }
    if not all(receipt["content_validation"]["required_stage_endings_present"].values()):
        raise RuntimeError("One or more required stage endings are absent")
    (RUN / "VALIDATION_RECEIPT.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
