"""CocoIndex v1 Phase 1 bridge for the Faith Through Physics canonization project."""
from __future__ import annotations

import json
import os
import pathlib
import re
import sqlite3
from collections.abc import Iterator
from typing import Any

# Force UTF-8 mode for all file I/O and stdout on Windows.
os.environ.setdefault("PYTHONUTF8", "1")

import cocoindex as coco
from cocoindex.connectors import localfs

from schema import AxiomNode, Edge, EntityNode, PaperNode, TruthPredicateNode
import bridge_runtime as bridge

DEFAULT_DB = "D:/GitHub/Canonizationv1/theophysics_pipeline.db"
DEFAULT_AXIOM_JS = (
    "D:/GitHub/Canonizationv1/Canonization-integration-20260904/workbench/axiom-all-nodes.js"
)

STOP_WORDS = {
    # Recommended base list.
    "the",
    "and",
    "or",
    "of",
    "in",
    "a",
    "an",
    "is",
    "are",
    "was",
    "were",
    "be",
    "been",
    "being",
    "to",
    "for",
    "from",
    "by",
    "with",
    "as",
    "on",
    "at",
    "it",
    "its",
    "this",
    "that",
    "these",
    "those",
    # Extra pronouns / sentence-starter function words that are not entities.
    "i",
    "you",
    "we",
    "he",
    "she",
    "they",
    "there",
    "here",
    "if",
    "not",
    "no",
    "but",
    "so",
    "then",
    "when",
    "where",
    "what",
    "who",
    "why",
    "how",
    "all",
    "each",
    "every",
    "some",
    "any",
    "do",
    "does",
    "did",
    "can",
    "could",
    "will",
    "would",
    "shall",
    "should",
    "may",
    "might",
    "must",
    "have",
    "has",
    "had",
}

_PUNCT_STRIP = """.,;:!?()[]{}"'’-–—"""


def _strip_punct(word: str) -> str:
    return word.strip(_PUNCT_STRIP)


@coco.fn(memo=True, version=1)
def extract_entities(text: str) -> list[tuple[str, str]]:
    """Deterministically extract capitalized 1-3 word phrases from *text*."""
    if not text:
        return []

    raw_words = text.split()
    results: list[tuple[str, str]] = []
    i = 0
    while i < len(raw_words):
        word = _strip_punct(raw_words[i])
        if word and word[0].isupper():
            run: list[str] = []
            j = i
            while j < len(raw_words) and len(run) < 3:
                candidate = _strip_punct(raw_words[j])
                if not candidate or not candidate[0].isupper():
                    break
                run.append(candidate)
                j += 1

            for length in range(1, len(run) + 1):
                phrase = run[:length]
                if all(p.lower() in STOP_WORDS for p in phrase):
                    continue
                display = " ".join(phrase)
                entity_id = display.lower()
                results.append((entity_id, display))

            # Move to the end of this capitalized run to avoid redundant overlap.
            i = j
        else:
            i += 1

    return results


@coco.fn(memo=True)
def load_papers(data: dict) -> list[PaperNode]:
    rows = data["tables"]["papers"]
    papers: list[PaperNode] = []
    for row in rows:
        papers.append(
            PaperNode(
                id=row["paper_id"],
                title=row["clean_title"] or "",
                source_sha256=row["source_sha256"] or "",
                chapter=row["chapter"] or "",
                series=row["series"] or "",
                domain=row["domain"] or "",
                content_type=row["content_type"] or "",
                paper_rating=row["paper_rating"],
                governing_question=row["governing_question"] or "",
                one_sentence_finding=row["one_sentence_finding"] or "",
                evd_support=row["evd_support"],
                evd_counter=row["evd_counter"],
                evd_balance=row["evd_balance"],
                truth_predicates_count=row["truth_predicates_count"],
                semantic_provider=row["semantic_provider"] or "",
                semantic_model=row["semantic_model"] or "",
                processed_date=row["processed_date"] or "",
            )
        )
    return papers


@coco.fn(memo=True)
def load_truth_predicates(data: dict) -> list[TruthPredicateNode]:
    rows = data["tables"]["truth_predicates"]
    predicates: list[TruthPredicateNode] = []
    for row in rows:
        predicates.append(
            TruthPredicateNode(
                id=f"predicate:{row['id']}",
                paper_id=row["paper_id"],
                predicate_num=row["predicate_num"],
                predicate_text=row["predicate_text"] or "",
                modality=row["modality"] if row["modality"] is not None else "",
                warrant=row["warrant"] if row["warrant"] is not None else "",
                formal_notation=row["formal_notation"] if row["formal_notation"] is not None else "",
            )
        )
    return predicates


@coco.fn(memo=True)
def load_axiom_nodes(text: str) -> list[AxiomNode]:
    match = re.search(
        r"window\.ALL_CANONICAL_AXIOM_NODES\s*=\s*(\[.*?\]);",
        text,
        re.DOTALL,
    )
    if not match:
        raise ValueError("Could not find ALL_CANONICAL_AXIOM_NODES array")
    raw_nodes = json.loads(match.group(1))
    axioms: list[AxiomNode] = []
    for node in raw_nodes:
        identity = node.get("identity", {})
        meaning = node.get("meaning_block", {})
        axioms.append(
            AxiomNode(
                id=identity.get("canonical_id", ""),
                canonical_id=identity.get("canonical_id", ""),
                uuid=identity.get("uuid", ""),
                domain=identity.get("domain", ""),
                status=identity.get("status", ""),
                formal_definition=meaning.get("formal_definition", ""),
                common_sense_meaning=meaning.get("common_sense_meaning", ""),
                governing_questions=meaning.get("governing_questions", {}) or {},
            )
        )
    return axioms


@coco.fn
def build_graph(
    papers: list[PaperNode],
    predicates: list[TruthPredicateNode],
    axioms: list[AxiomNode],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Assemble nodes and edges from the canonical sources."""
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    entity_map: dict[str, str] = {}

    for paper in papers:
        nodes.append(paper.to_dict())

    for predicate in predicates:
        nodes.append(predicate.to_dict())
        edges.append(
            Edge(
                from_id=predicate.paper_id,
                to_id=predicate.id,
                rel_type="HAS_PREDICATE",
            ).to_dict()
        )

        for entity_id, display in extract_entities(predicate.predicate_text):
            entity_map.setdefault(entity_id, display)
            edges.append(
                Edge(
                    from_id=predicate.id,
                    to_id=entity_id,
                    rel_type="MENTIONS",
                ).to_dict()
            )

    for axiom in axioms:
        nodes.append(axiom.to_dict())
        source_texts = [
            axiom.formal_definition,
            axiom.common_sense_meaning,
        ]
        for source_text in source_texts:
            for entity_id, display in extract_entities(source_text):
                entity_map.setdefault(entity_id, display)
                edges.append(
                    Edge(
                        from_id=axiom.id,
                        to_id=entity_id,
                        rel_type="MENTIONS",
                    ).to_dict()
                )

    for entity_id, display in sorted(entity_map.items()):
        nodes.append(EntityNode(id=entity_id, display_name=display).to_dict())

    return nodes, edges


@coco.lifespan
def theophysics_lifespan(builder: coco.EnvironmentBuilder) -> Iterator[None]:
    builder.settings.db_path = bridge.owned_home() / "state"
    yield


@coco.fn
def app_main() -> None:
    owned = bridge.owned_home()
    legacy = bridge.snapshot(os.environ.get("THEOPHYSICS_DB", DEFAULT_DB), ["papers", "truth_predicates"])
    registry_data = bridge.snapshot(os.environ.get("REGISTRY_DB", str(bridge.OS_ROOT/"_data/registry.sqlite")), ["files","works","versions","series","nabla"])
    axiom_path = pathlib.Path(os.environ.get("AXIOM_NODES_JS", DEFAULT_AXIOM_JS)).resolve(strict=True)
    axiom_text = axiom_path.read_text(encoding="utf-8")
    papers = load_papers(legacy)
    predicates = load_truth_predicates(legacy)
    axioms = load_axiom_nodes(axiom_text)
    legacy_nodes, legacy_edges = build_graph(papers, predicates, axioms)
    legacy_nodes, legacy_edges = bridge.namespace_legacy(legacy_nodes, legacy_edges, legacy["source"], str(axiom_path))
    bridge.verify_sources(registry_data)
    registry_nodes, registry_edges = bridge.project_registry(registry_data)
    nodes = sorted(legacy_nodes+registry_nodes, key=lambda n:n["id"])
    links = bridge.exact_links(nodes)
    edges = sorted(legacy_edges+registry_edges+links,key=bridge.encode)
    validation = bridge.validate(nodes,edges)
    manifest = {"schema":bridge.SCHEMA,"hub":bridge.HUB,"legacy_snapshot":legacy["fingerprint"],
                "registry_snapshot":registry_data["fingerprint"],"axiom_fingerprint":bridge.fingerprint(axiom_text),
                "source_registry":registry_data["source"],"exact_source_links":len(links),
                "unlinked_pilot_sources":sum(n["type"]=="FileInstance" and not any(e["from_id"]==n["id"] for e in links) for n in registry_nodes),
                "cocoindex_version":"1.0.26","validation":validation}
    preview = "# Coco registry pilot\n\nCandidate graph only; no source writes or admissions.\n\n"+"\n".join(f"- {k}: {v}" for k,v in validation.items())+f"\n- Exact source links: {len(links)}\n- Unlinked pilot sources: {manifest['unlinked_pilot_sources']}\n"
    for name, value in {"nodes.json":nodes,"edges.json":edges,"manifest.json":manifest,"validation.json":validation}.items():
        localfs.declare_file(owned/"output"/name,bridge.encode(value),create_parent_dirs=True)
    localfs.declare_file(owned/"output/PREVIEW.md",preview,create_parent_dirs=True)


app = coco.App(coco.AppConfig(name="TheophysicsRegistryBridgeV1"),app_main)

if __name__ == "__main__":
    import importlib.metadata
    if importlib.metadata.version("cocoindex") != "1.0.26":
        raise RuntimeError("This bridge is pinned to CocoIndex 1.0.26")
    with coco.runtime():
        app.update_blocking(report_to_stdout=True)
