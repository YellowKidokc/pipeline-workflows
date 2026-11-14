"""Attach and extract the machine-readable Math Translation Layer companion."""
from __future__ import annotations

import json
from typing import Any

BEGIN = "<!-- THEOPHYSICS_MTL_BEGIN v1 -->"
END = "<!-- THEOPHYSICS_MTL_END -->"
JSON_KEY = "_math_translation_layer"
EMPTY = {
    "schema": "theophysics.reader_companion/1.0",
    "identity": {
        "parent_public_id": "",
        "parent_root_uuid": "",
        "artifact_id": "",
        "artifact_uuid": "",
        "identity_status": "MISSING_REQUIRES_REGISTRY",
    },
    "math_translation": {"entries": []},
    "reader_bridge": {
        "common_sense": "",
        "central_analogy": {"title": "", "one_sentence_setup": "", "steps": [], "where_it_breaks": ""},
        "theophysics_lens": "",
        "limits": "",
    },
    "definitions": [],
}


def _empty() -> dict[str, Any]:
    """Return an independent empty companion."""
    return json.loads(json.dumps(EMPTY))


def _valid(companion: Any) -> bool:
    return (
        isinstance(companion, dict)
        and isinstance(companion.get("identity"), dict)
        and isinstance(companion.get("math_translation"), dict)
        and isinstance(companion["math_translation"].get("entries"), list)
        and isinstance(companion.get("reader_bridge"), dict)
        and isinstance(companion.get("definitions"), list)
    )


def stamp_identity(
    companion: dict[str, Any],
    *,
    parent_public_id: str = "",
    parent_root_uuid: str = "",
    artifact_id: str = "",
    artifact_uuid: str = "",
) -> dict[str, Any]:
    """Stamp registry-supplied identity without minting any UUID."""
    result = json.loads(json.dumps(companion))
    identity = result.setdefault("identity", {})
    identity.update(
        {
            "parent_public_id": parent_public_id,
            "parent_root_uuid": parent_root_uuid,
            "artifact_id": artifact_id,
            "artifact_uuid": artifact_uuid,
            "identity_status": (
                "REGISTRY_SUPPLIED"
                if parent_public_id and parent_root_uuid and artifact_id and artifact_uuid
                else "MISSING_REQUIRES_REGISTRY"
            ),
        }
    )
    return result


def split_text(text: str) -> tuple[str, dict[str, Any], list[str]]:
    """Return primary text, MTL object, and non-fatal extraction warnings."""
    if BEGIN not in text:
        return text, _empty(), ["reader companion block missing"]
    before, remainder = text.split(BEGIN, 1)
    if END not in remainder:
        return text, _empty(), ["reader companion end marker missing"]
    raw, trailing = remainder.split(END, 1)
    warnings = []
    if trailing.strip():
        warnings.append("content found after MTL end marker")
    try:
        mtl = json.loads(raw.strip())
    except ValueError as exc:
        return before.rstrip(), _empty(), [f"reader companion JSON invalid: {exc}"]
    if not _valid(mtl):
        return before.rstrip(), _empty(), ["reader companion has invalid schema"]
    return before.rstrip(), mtl, warnings


def split_json(data: Any) -> tuple[Any, dict[str, Any], list[str]]:
    """Remove the reserved MTL member from a JSON response."""
    if not isinstance(data, dict):
        return data, _empty(), ["JSON response cannot carry top-level reader companion"]
    primary = dict(data)
    mtl = primary.pop(JSON_KEY, None)
    if mtl is None:
        return primary, _empty(), ["reader companion JSON member missing"]
    if not _valid(mtl):
        return primary, _empty(), ["reader companion JSON member has invalid schema"]
    return primary, mtl, []
