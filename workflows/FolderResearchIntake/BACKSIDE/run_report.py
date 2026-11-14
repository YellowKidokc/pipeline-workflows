#!/usr/bin/env python3
"""Launch or resume an LDR corpus report and save it into a workflow OUTBOX."""

from __future__ import annotations

import argparse
import getpass
import json
import re
import time
from datetime import datetime
from pathlib import Path

import requests


TERMINAL = {"completed", "failed", "cancelled", "terminated", "error"}


def csrf_from_html(text: str) -> str:
    match = re.search(r'name="csrf_token" value="([^"]+)"', text)
    if not match:
        raise RuntimeError("CSRF token not found")
    return match.group(1)


def login(base: str, username: str, password: str) -> requests.Session:
    session = requests.Session()
    page = session.get(f"{base}/auth/login", timeout=60)
    page.raise_for_status()
    response = session.post(
        f"{base}/auth/login",
        data={"username": username, "password": password, "csrf_token": csrf_from_html(page.text)},
        timeout=120,
    )
    response.raise_for_status()
    if not session.get(f"{base}/auth/check", timeout=60).json().get("authenticated"):
        raise RuntimeError("Local Deep Research authentication failed")
    csrf = session.get(f"{base}/auth/csrf-token", timeout=60).json()["csrf_token"]
    session.headers.update({"X-CSRFToken": csrf, "X-CSRF-Token": csrf})
    return session


def collection_id_for(session: requests.Session, base: str, name: str) -> str:
    response = session.get(f"{base}/library/api/collections", timeout=120)
    response.raise_for_status()
    body = response.json()
    collections = body.get("collections", body)
    match = next((item for item in collections if item.get("name") == name), None)
    if not match:
        raise RuntimeError(f"Collection not found: {name}")
    return str(match["id"])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--collection", required=True)
    parser.add_argument("--username", required=True)
    parser.add_argument("--query", required=True)
    parser.add_argument("--outbox", required=True, type=Path)
    parser.add_argument("--label", default="research")
    parser.add_argument("--url", default="http://127.0.0.1:5000")
    parser.add_argument("--research-id")
    parser.add_argument("--iterations", type=int, default=4)
    parser.add_argument("--questions", type=int, default=5)
    parser.add_argument("--provider", help="Optional LLM provider override; otherwise use LDR settings")
    parser.add_argument("--model", help="Optional model override; otherwise use LDR settings")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    base = args.url.rstrip("/")
    password = getpass.getpass(f"Password for {args.username}: ")
    session = login(base, args.username, password)
    research_id = args.research_id
    collection_id = collection_id_for(session, base, args.collection)

    if not research_id:
        payload = {
            "query": args.query,
            "mode": "detailed",
            "search_engine": f"collection_{collection_id}",
            "strategy": "source-based",
            "iterations": args.iterations,
            "questions_per_iteration": args.questions,
        }
        if args.provider:
            payload["model_provider"] = args.provider
        if args.model:
            payload["model"] = args.model
        response = session.post(f"{base}/api/start_research", json=payload, timeout=180)
        response.raise_for_status()
        body = response.json()
        research_id = body.get("research_id")
        if not research_id:
            raise RuntimeError(f"Research did not start: {body}")
        print(f"Research started: {research_id}", flush=True)

    last_message = None
    while True:
        response = session.get(f"{base}/api/research/{research_id}/status", timeout=60)
        response.raise_for_status()
        status_payload = response.json()
        status = status_payload.get("status") or status_payload.get("research_status")
        message = (status_payload.get("log_entry") or {}).get("message")
        if message != last_message:
            print(f"[{status_payload.get('progress', 0)}%] {message or status}", flush=True)
            last_message = message
        if status in TERMINAL:
            break
        time.sleep(15)

    if status != "completed":
        print(json.dumps(status_payload, indent=2))
        return 1

    response = session.get(f"{base}/api/report/{research_id}", timeout=180)
    response.raise_for_status()
    report_payload = response.json()
    content = report_payload.get("content") or report_payload.get("report_content") or report_payload.get("report") or ""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = args.outbox.resolve() / f"{stamp}_{re.sub(r'[^A-Za-z0-9._-]+', '_', args.label)}"
    report_dir.mkdir(parents=True, exist_ok=False)
    (report_dir / "REPORT.md").write_text(content, encoding="utf-8")
    (report_dir / "report_api_payload.json").write_text(
        json.dumps(report_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    receipt = {
        "research_id": research_id,
        "collection_name": args.collection,
        "collection_id": collection_id,
        "query": args.query,
        "status": status,
        "report_characters": len(content),
        "report_words": len(content.split()),
        "browser_url": f"{base}/results/{research_id}",
        "report_path": str(report_dir / "REPORT.md"),
    }
    (report_dir / "RECEIPT.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
