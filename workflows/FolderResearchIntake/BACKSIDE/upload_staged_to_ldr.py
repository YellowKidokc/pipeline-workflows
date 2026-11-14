#!/usr/bin/env python3
"""Upload one staging snapshot to a Local Deep Research collection."""

from __future__ import annotations

import argparse
import getpass
import json
import mimetypes
import os
import re
from pathlib import Path

import requests


def csrf_from_html(text: str) -> str:
    match = re.search(r'name="csrf_token" value="([^"]+)"', text)
    if not match:
        raise RuntimeError("CSRF token not found on login page")
    return match.group(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Add every canonical staged document to one LDR collection."
    )
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--collection", required=True)
    parser.add_argument("--username", required=True)
    parser.add_argument("--url", default="http://127.0.0.1:5000")
    parser.add_argument("--batch-size", type=int, default=20)
    parser.add_argument("--password-env", help="Environment variable containing the password")
    parser.add_argument("--start-index", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 1 <= args.batch_size <= 100:
        raise SystemExit("--batch-size must be between 1 and 100")
    run_dir = args.run_dir.resolve()
    manifest_path = run_dir / "manifest.jsonl"
    if not manifest_path.is_file():
        raise SystemExit(f"Manifest not found: {manifest_path}")

    password = os.environ.get(args.password_env, "") if args.password_env else ""
    if not password:
        password = getpass.getpass(f"Password for {args.username}: ")

    records = []
    with manifest_path.open("r", encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            record = json.loads(line)
            if record.get("status") == "canonical" and record.get("staged_path"):
                path = Path(record["staged_path"])
                if path.is_file():
                    records.append((record, path))

    session = requests.Session()
    base = args.url.rstrip("/")
    login_page = session.get(f"{base}/auth/login", timeout=60)
    login_page.raise_for_status()
    login = session.post(
        f"{base}/auth/login",
        data={
            "username": args.username,
            "password": password,
            "csrf_token": csrf_from_html(login_page.text),
        },
        timeout=120,
    )
    login.raise_for_status()
    auth = session.get(f"{base}/auth/check", timeout=60).json()
    if not auth.get("authenticated"):
        raise RuntimeError("Local Deep Research authentication failed")
    csrf = session.get(f"{base}/auth/csrf-token", timeout=60).json()["csrf_token"]
    session.headers.update({"X-CSRF-Token": csrf})

    for key, value in (
        ("local_search_embedding_provider", "ollama"),
        ("local_search_embedding_model", "nomic-embed-text:latest"),
    ):
        response = session.put(
            f"{base}/settings/api/{key}", json={"value": value}, timeout=120
        )
        response.raise_for_status()

    response = session.get(f"{base}/library/api/collections", timeout=120)
    response.raise_for_status()
    body = response.json()
    collections = body.get("collections", body)
    existing_collection = next(
        (item for item in collections if item.get("name") == args.collection), None
    )
    if existing_collection:
        collection_id = existing_collection["id"]
    else:
        response = session.post(
            f"{base}/library/api/collections",
            json={
                "name": args.collection,
                "description": f"Provenance-preserving staged corpus from {run_dir}",
                "type": "user_collection",
                "is_public": False,
                "agent_enabled": True,
            },
            timeout=120,
        )
        response.raise_for_status()
        collection_id = response.json()["collection"]["id"]

    response = session.get(
        f"{base}/library/api/collections/{collection_id}/documents", timeout=120
    )
    response.raise_for_status()
    existing_names = {
        item.get("filename") for item in response.json().get("documents", [])
    }
    pending = [(record, path) for record, path in records if path.name not in existing_names]
    batch_receipts = []
    for offset in range(0, len(pending), args.batch_size):
        batch = pending[offset : offset + args.batch_size]
        handles = []
        try:
            files = []
            for _, path in batch:
                handle = path.open("rb")
                handles.append(handle)
                mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
                files.append(("files", (path.name, handle, mime)))
            response = session.post(
                f"{base}/library/api/collections/{collection_id}/upload",
                files=files,
                data={"pdf_storage": "text_only"},
                timeout=1800,
            )
            response.raise_for_status()
            batch_receipts.append(
                {
                    "offset": offset,
                    "filenames": [path.name for _, path in batch],
                    "response": response.json(),
                }
            )
        finally:
            for handle in handles:
                handle.close()

    index_response = None
    if args.start_index:
        response = session.post(
            f"{base}/library/api/collections/{collection_id}/index/start",
            json={"force_reindex": False},
            timeout=180,
        )
        response.raise_for_status()
        index_response = response.json()

    receipt = {
        "run_directory": str(run_dir),
        "collection_name": args.collection,
        "collection_id": collection_id,
        "canonical_files": len(records),
        "already_present": len(records) - len(pending),
        "uploaded_this_run": len(pending),
        "batch_receipts": batch_receipts,
        "index_response": index_response,
    }
    receipt_path = run_dir / "ldr_upload_receipt.json"
    receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps({key: value for key, value in receipt.items() if key != "batch_receipts"}, indent=2))
    print(f"Receipt: {receipt_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

