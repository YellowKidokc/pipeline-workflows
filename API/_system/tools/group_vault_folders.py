"""Tuck related sibling folders under a group folder (one level deeper), in the faiththruphysics.com vault tree.

David 2026-11-06: "I really don't like to be 2 folders out but in this instance probably good ... if it's more
than two can we try to do that". So: a group only when 3+ siblings share a theme. Children keep their exact names
(so every old folder is still recognizable); only their parent changes.

    python group_vault_folders.py            # preflight + show plan, change nothing
    python group_vault_folders.py --apply    # rename (same volume), write undo + receipt
    python group_vault_folders.py --undo UNDO_FILE
"""
import json
import os
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\David\Documents\faiththruphysics.com")
NAS_ROOT = Path(r"\\192.168.2.50\h_hp\Desktop\THEOPHYSICS_VAULT")   # --nas; kept here so no UNC path goes through a shell
if "--nas" in sys.argv:
    ROOT = NAS_ROOT

PLAN = {
    "00_ORIENTATION_AND_INBOX": {
        "01_INBOX": ["01_INBOX_UNSORTED", "02_INBOX_FROM_AI", "03_INBOX_FROM_DESKTOP", "04_INBOX_FROM_NAS",
                     "05_INBOX_FROM_WEB", "06_INBOX_FROM_EMAIL", "07_INBOX_FROM_TRANSCRIPTS", "08_INBOX_FROM_IMPORTS",
                     "09_INBOX_FROM_OTHER_VAULTS", "90_INBOX_PROCESSED_RECEIPTS", "99_INBOX_EXCEPTIONS"],
    },
    "10_ACTIVE_EFFORTS": {
        "02_PROJECT_DOCUMENTS": ["02_PROJECT_BRIEFS", "03_PROJECT_PLANS", "18_PROJECT_RECEIPTS", "19_PROJECT_SNAPSHOTS"],
        "04_CURRENT_WORK": ["04_CURRENT_DRAFTS", "05_CURRENT_RESEARCH", "06_CURRENT_EXPERIMENTS", "07_CURRENT_CODE",
                            "08_CURRENT_DATA", "09_CURRENT_REVIEWS", "10_CURRENT_OBJECTIONS", "11_CURRENT_DECISIONS",
                            "12_CURRENT_HANDOFFS", "13_CURRENT_OUTPUTS"],
        "14_STATUS_AND_NEXT": ["14_BLOCKED_AND_WAITING", "15_NEXT_ACTIONS", "16_SESSION_NOTES", "17_AI_CREW_ASSIGNMENTS"],
    },
    "20_KNOWLEDGE_ATLAS": {
        "01_FOUNDATIONS": ["01_FIRST_PRINCIPLES", "02_AXIOMS", "03_TERMS", "04_DEFINITIONS", "05_CONCEPTS",
                           "06_PROPOSITIONS"],
        "07_MODELS_AND_MECHANISMS": ["07_MODELS", "08_EQUATIONS", "09_MECHANISMS", "10_LAWS_AND_PRINCIPLES"],
        "11_ARGUMENTS_AND_BRIDGES": ["11_ARGUMENTS", "12_ARGUMENT_CHAINS", "13_DEPENDENCY_GRAPHS",
                                     "14_RELATIONSHIP_MAPS", "15_BRIDGES", "37_CROSS_DOMAIN_ANALOGIES"],
        "17_THEOPHYSICS_CORE": ["17_MASTER_EQUATION", "18_PSYCHOLOGICAL_MECHANICS", "19_MORAL_MECHANICS",
                                "20_INFORMATION_AND_ENTROPY", "21_GRACE_AND_REPAIR", "22_FREE_WILL_AND_MEASUREMENT",
                                "23_LOGOS_AND_INTELLIGIBILITY"],
        "24_THEOLOGY": ["24_CREATION_AND_ORDER", "25_SIN_CORRUPTION_AND_ENTROPY", "26_REDEMPTION_AND_RESTORATION",
                        "27_WORLDWIDE_FAIRNESS", "28_SALVATION_AND_JUDGMENT", "29_CHRISTOLOGY", "30_TRINITY",
                        "31_RESURRECTION", "32_MIRACLES", "33_PROPHECY", "34_SCRIPTURE", "35_CHURCH_AND_FORMATION",
                        "36_LIVED_EXPERIENCE"],
        "38_TESTING_AND_LIMITS": ["38_THOUGHT_EXPERIMENTS", "39_TEST_CASES", "40_COUNTEREXAMPLES",
                                  "41_OPEN_QUESTIONS", "42_DISPUTED_INTERPRETATIONS", "43_KNOWN_LIMITATIONS",
                                  "44_KILL_CONDITIONS", "45_UNCERTAINTY_REGISTRY", "46_NOVELTY_AND_PRIOR_ART"],
        "47_NAVIGATION": ["16_DOMAINS", "47_MAPS_OF_CONTENT", "48_SERIES_AND_CHAINS", "49_NOTEBOOK_CHAINS"],
    },
    "30_SOURCES_AND_RESEARCH": {
        "01_SOURCES_BY_LEVEL": ["01_PRIMARY_SOURCES", "02_SECONDARY_SOURCES", "03_TERTIARY_SOURCES"],
        "04_SOURCES_BY_FIELD": ["04_BIBLICAL_SOURCES", "05_HISTORICAL_SOURCES", "06_SCIENTIFIC_SOURCES",
                                "07_PHILOSOPHICAL_SOURCES", "08_THEOLOGICAL_SOURCES", "09_SOCIAL_SCIENCE_SOURCES",
                                "10_ECONOMIC_AND_POLITICAL_SOURCES", "11_TECHNOLOGY_AND_AI_SOURCES", "12_MEDIA_SOURCES"],
        "14_RESEARCH_WORK": ["14_RESEARCH_NOTES", "15_LITERATURE_REVIEWS", "16_PRIOR_ART_SEARCHES",
                             "17_SOURCE_COMPARISONS", "24_RESEARCH_QUESTIONS", "25_RESEARCH_PROTOCOLS",
                             "26_REPLICATION_MATERIALS"],
        "18_CITATIONS_AND_PROVENANCE": ["18_QUOTATION_LEDGER", "19_CITATION_LIBRARY", "20_BIBLIOGRAPHIES",
                                        "21_SOURCE_MANIFESTS", "22_PROVENANCE_AND_HASHES", "31_SOURCE_LICENSES"],
        "27_EVIDENCE_PROBLEMS": ["27_NEGATIVE_RESULTS", "28_CONTRADICTORY_EVIDENCE", "29_UNVERIFIED_SOURCES",
                                 "30_PAYWALLED_OR_INACCESSIBLE"],
        "32_DATA_CAPTURES_AND_EXPORTS": ["13_WEB_CAPTURES", "23_RETRIEVAL_RESULTS", "32_RESEARCH_DATA",
                                         "33_RESEARCH_EXPORTS"],
    },
    "40_CANONIZATION": {
        "04_CANON_GOVERNANCE": ["04_CANON_DECISIONS", "05_CANON_CHANGE_LOG", "06_CANON_REGISTRY",
                                "07_CANON_IDENTIFIERS", "08_CANON_RELEASES", "09_CANON_DEPENDENCY_GRAPH",
                                "10_CANON_CORRECTIONS", "11_CANON_FAQ_AND_DISCLOSURES", "12_CANON_REVIEW_CALENDAR"],
    },
    "50_PRODUCTION_AND_PUBLICATION": {
        "01_WRITTEN_WORKS": ["01_STORIES_AND_ARTICLES", "02_SUPPORT_PAPERS", "03_FORMAL_PAPERS", "04_BOOKS",
                             "05_SERIES_AND_ARGUMENT_CHAINS"],
        "06_CHANNELS_AND_FORMATS": ["06_WEBSITE", "07_SOCIAL_AND_SHORT_FORM", "08_VIDEO", "09_AUDIO_AND_PODCAST",
                                    "10_PRESENTATIONS", "11_INFOGRAPHICS_AND_FIGURES", "15_COURSES_AND_TEACHING",
                                    "16_INTERACTIVE_TOOLS", "19_TRANSLATIONS", "20_ACCESSIBLE_VERSIONS"],
        "12_DISTRIBUTION": ["12_SUBMISSIONS", "13_OUTREACH", "14_PRESS_AND_MEDIA_KITS", "17_PUBLIC_DATASETS",
                            "18_PUBLIC_SOURCE_PACKETS"],
        "21_PRE_PUBLICATION_CHECKS": ["21_EDITORIAL_REVIEW", "22_FACT_CHECK", "23_CITATION_CHECK",
                                      "24_LEGAL_AND_LICENSE_REVIEW"],
        "25_RELEASE_STATUS": ["25_READY_TO_PUBLISH", "26_PUBLISHED", "27_REVISIONS", "28_WITHDRAWN",
                              "29_ANALYTICS_AND_RESPONSE"],
    },
    "60_MEDIA_AND_DATA": {
        "01_MEDIA_FILES": ["01_IMAGES", "02_AUDIO", "03_VIDEO", "04_TRANSCRIPTS", "05_PDFS"],
        "06_DATA_FILES": ["06_SPREADSHEETS", "07_DATABASES", "08_STRUCTURED_DATA", "09_DATASETS"],
        "10_AI_AND_ANALYSIS_OUTPUTS": ["10_MODEL_INPUTS", "11_MODEL_OUTPUTS", "12_EMBEDDINGS", "13_VECTOR_INDEXES",
                                       "14_CLASSIFICATION_RESULTS", "15_CLUSTERING_RESULTS"],
        "16_VISUAL_DATA": ["16_GRAPHS_AND_NETWORKS", "17_TIMELINES", "18_MAPS", "19_VISUALIZATIONS"],
        "20_CAPTURES_AND_CONVERSIONS": ["20_WEB_CAPTURES", "21_OCR_OUTPUTS", "22_CONVERSION_OUTPUTS"],
        "23_PROVENANCE_AND_REVIEW": ["23_MEDIA_MANIFESTS", "24_DATA_PROVENANCE", "25_LICENSES_AND_RIGHTS",
                                     "26_DUPLICATE_REPORTS", "27_MEDIA_REVIEW", "28_DATA_REVIEW"],
    },
    "70_PEOPLE_AND_WORLDVIEWS": {
        "01_PEOPLE_AND_PROFILES": ["01_PEOPLE", "12_BIOGRAPHIES", "13_INFLUENCE_MAPS", "14_QUOTATION_PROFILES",
                                   "15_CONTRIBUTOR_PROFILES", "90_HISTORICAL_PROFILES"],
        "02_TRADITIONS_AND_WORLDVIEWS": ["02_TRADITIONS", "03_WORLD_RELIGIONS", "04_WORLDVIEWS",
                                         "16_TRADITIONAL_INTERPRETATIONS", "17_ESCHATOLOGICAL_MODELS",
                                         "18_ETHICAL_SYSTEMS", "19_POLITICAL_PHILOSOPHIES", "20_ECONOMIC_WORLDVIEWS"],
        "05_ENGAGEMENT_AND_DEBATE": ["05_RIVAL_MODELS", "06_STEELMAN_ARGUMENTS", "07_OBJECTIONS", "08_RESPONSES",
                                     "09_COMPARISON_MATRICES", "10_DEBATES", "11_DIALOGUES"],
    },
    "80_SYSTEM_TOOLS_AND_AUTOMATION": {
        "01_SYSTEMS": ["01_DAVID_OS", "02_FIS", "03_API_HUB", "04_MCP", "05_MATTERMOST_COMMUNICATION", "06_AI_CREW",
                       "07_PIPELINE_WORKFLOWS"],
        "08_JOBS_AND_ACTIONS": ["08_ACTION_LIBRARY", "09_JOB_RECIPES", "10_JOB_RUNS", "11_JOB_RECEIPTS",
                                "48_TOOL_RECEIPTS"],
        "12_CONTRACTS_AND_CONFIG": ["12_SHARED_CONTRACTS", "13_SCHEMAS", "14_REGISTRIES", "29_PROMPTS",
                                    "30_TEMPLATES", "31_CONFIGURATIONS", "32_ENVIRONMENT_FILES"],
        "15_TOOLS_BY_LANGUAGE": ["15_PYTHON_TOOLS", "16_RUST_TOOLS", "17_POWERSHELL_TOOLS", "18_BATCH_LAUNCHERS",
                                 "19_WEB_TOOLS", "20_DESKTOP_APPLICATIONS"],
        "21_INFRASTRUCTURE": ["21_NAS_SERVICES", "22_CLOUDFLARE", "23_GITHUB_AUTOMATION", "24_DATABASE_SERVICES",
                              "25_SEARCH_AND_INDEXING", "26_EMBEDDING_SERVICES", "27_MODEL_SERVICES",
                              "28_MODEL_REGISTRY"],
        "33_OPERATIONS": ["33_DEPLOYMENT", "34_INSTALLERS", "35_STARTUP_AND_SCHEDULING", "36_MONITORING",
                          "37_LOGS", "38_TESTS", "43_BACKUP_AUTOMATION", "44_MIGRATION_TOOLS",
                          "45_COMPATIBILITY_ADAPTERS"],
        "40_SECURITY_AND_ACCESS": ["40_SECURITY", "41_PERMISSIONS", "42_SECRETS_REFERENCES"],
    },
    "90_ARCHIVE_AND_RECOVERY": {
        "01_SUPERSEDED_AND_OLD": ["01_SUPERSEDED_DOCUMENTS", "02_SUPERSEDED_CANON", "03_OLD_DRAFTS",
                                  "04_OLD_PROJECTS", "05_OLD_VAULTS", "06_OLD_REPOSITORIES", "07_OLD_CODE",
                                  "08_OLD_DATA", "09_OLD_MEDIA", "10_OLD_DATABASES", "11_OLD_MODELS", "12_OLD_EXPORTS"],
        "13_SNAPSHOTS_AND_BACKUPS": ["13_IMPORT_SNAPSHOTS", "14_MIGRATION_SNAPSHOTS", "15_VAULT_SNAPSHOTS",
                                     "16_REPOSITORY_SNAPSHOTS", "17_SYSTEM_SNAPSHOTS", "18_BACKUPS"],
        "19_RECOVERY": ["19_RECOVERY_PACKAGES", "20_ROLLBACK_PACKAGES", "21_QUARANTINE_RELEASES",
                        "34_RECOVERY_INSTRUCTIONS"],
        "22_STRAYS_AND_DUPLICATES": ["22_DUPLICATE_OCCURRENCES", "23_CONFLICT_COPIES", "24_ORPHANED_FILES",
                                     "25_UNCLAIMED_IMPORTS", "26_DEAD_FORKS"],
        "27_RETIRED": ["27_ABANDONED_EXPERIMENTS", "28_RETIRED_PIPELINES", "29_RETIRED_TEMPLATES",
                       "30_RETIRED_PROMPTS"],
        "31_RECORDS_AND_RETENTION": ["31_RECEIPTS", "32_MANIFESTS", "33_CHECKSUMS", "35_RETENTION_SCHEDULES",
                                     "36_30_DAY_EXPORTS", "37_LONG_TERM_PRESERVATION"],
    },
    "99_REVIEW_AND_QUARANTINE": {
        "01_CLASSIFICATION_ISSUES": ["01_UNCLASSIFIED", "02_LOW_CONFIDENCE_CLASSIFICATION",
                                     "03_MULTIPLE_POSSIBLE_LOCATIONS", "38_CLASSIFIER_DISAGREEMENTS",
                                     "39_NEGATIVE_CONTROL_FAILURES"],
        "04_NEEDS_REVIEW": ["04_NEEDS_HUMAN_DECISION", "05_NEEDS_DAVID_APPROVAL", "06_NEEDS_SOURCE_VERIFICATION",
                            "07_NEEDS_FACT_CHECK", "08_NEEDS_CITATION_CHECK", "09_NEEDS_THEOLOGICAL_REVIEW",
                            "10_NEEDS_SCIENTIFIC_REVIEW", "11_NEEDS_MATHEMATICAL_REVIEW", "12_NEEDS_LEAN_VERIFICATION",
                            "13_NEEDS_LEGAL_OR_LICENSE_REVIEW", "14_NEEDS_PRIVACY_REVIEW"],
        "15_DUPLICATES_AND_COLLISIONS": ["15_CONFLICTING_VERSIONS", "16_POSSIBLE_EXACT_DUPLICATES",
                                         "17_POSSIBLE_NEAR_DUPLICATES", "18_VERSION_FAMILIES", "19_NAME_COLLISIONS",
                                         "20_PATH_COLLISIONS"],
        "21_MISSING_BROKEN_EMPTY": ["21_BROKEN_LINKS", "22_MISSING_SOURCES", "23_MISSING_METADATA",
                                    "24_MISSING_HASHES", "25_CORRUPT_FILES", "26_UNREADABLE_FILES", "27_EMPTY_FILES",
                                    "28_EMPTY_FOLDERS", "29_TINY_FOLDERS", "30_ORPHANED_FILES"],
        "31_SAFETY": ["31_UNSAFE_FILE_TYPES", "32_SUSPICIOUS_CONTENT", "33_PROMPT_INJECTION_REVIEW",
                      "34_AI_OUTPUT_REVIEW"],
        "35_PROCESSING_FAILURES": ["35_CONVERSION_FAILURES", "36_EXTRACTION_FAILURES", "37_OCR_FAILURES"],
        "40_PROPOSALS": ["40_ROUTING_PROPOSALS", "41_RENAME_PROPOSALS", "42_ARCHIVE_PROPOSALS",
                         "43_QUARANTINE_PROPOSALS", "44_DELETION_PROPOSALS"],
        "47_RECOVERY_AND_RESOLUTION": ["47_ROLLBACK_REQUIRED", "48_MANUAL_RECOVERY", "49_RESOLVED_PENDING_RECEIPT"],
        "90_QUARANTINE": ["90_QUARANTINE_ACTIVE", "91_QUARANTINE_APPROVED_FOR_RELEASE",
                          "92_QUARANTINE_APPROVED_FOR_ARCHIVE", "93_QUARANTINE_APPROVED_FOR_DELETION"],
    },
}


def remap(rel: str) -> str:
    """Old flat vault path -> grouped path. '99_REVIEW_AND_QUARANTINE/02_LOW_CONFIDENCE_CLASSIFICATION' ->
    '99_REVIEW_AND_QUARANTINE/01_CLASSIFICATION_ISSUES/02_LOW_CONFIDENCE_CLASSIFICATION'. Unaffected paths pass through."""
    sep = "\\" if "\\" in rel and "/" not in rel else "/"
    parts = rel.replace("\\", "/").split("/")
    if len(parts) >= 2:
        for group, kids in PLAN.get(parts[0], {}).items():
            if parts[1] in kids:
                parts.insert(1, group)
                break
    return sep.join(parts)


def count_files(p: Path) -> int:
    return sum(len(f) for _, _, f in os.walk(p))


def preflight() -> list[str]:
    errors = []
    for top, groups in PLAN.items():
        base = ROOT / top
        if not base.is_dir():
            errors.append(f"missing top folder: {top}")
            continue
        seen = set()
        for group, kids in groups.items():
            if len(kids) < 3:
                errors.append(f"{top}/{group}: fewer than 3 children (rule is 3+)")
            if (base / group).exists():
                errors.append(f"{top}/{group}: group folder already exists")
            for k in kids:
                if k in seen:
                    errors.append(f"{top}/{k}: listed in two groups")
                seen.add(k)
                if not (base / k).is_dir():
                    errors.append(f"{top}/{k}: source folder missing")
    return errors


def main() -> int:
    if "--undo" in sys.argv:
        undo = json.loads(Path(sys.argv[sys.argv.index("--undo") + 1]).read_text(encoding="utf-8"))
        before = count_files(ROOT)
        for step in reversed(undo["moves"]):
            os.rename(step["to"], step["from"])
        for g in undo["created_groups"]:
            if not os.listdir(g):
                os.rmdir(g)
        print(f"undone {len(undo['moves'])} moves; files {before} -> {count_files(ROOT)}")
        return 0

    errors = preflight()
    n_moves = sum(len(k) for g in PLAN.values() for k in g.values())
    print(f"plan: {sum(len(g) for g in PLAN.values())} groups, {n_moves} folders tucked one level deeper")
    for top, groups in PLAN.items():
        left = sorted(set(os.listdir(ROOT / top)) - {k for ks in groups.values() for k in ks}) if (ROOT / top).is_dir() else []
        print(f"  {top}: {len(groups)} groups; stays at top: {', '.join(x for x in left)}")
    if errors:
        print("PREFLIGHT FAILED:\n  " + "\n  ".join(errors))
        return 1
    if "--apply" not in sys.argv:
        print("preflight OK. Nothing changed (run with --apply).")
        return 0

    before = count_files(ROOT)
    moves, created = [], []
    for top, groups in PLAN.items():
        for group, kids in groups.items():
            g = ROOT / top / group
            g.mkdir()
            created.append(str(g))
            for k in kids:
                src, dst = ROOT / top / k, g / k
                os.rename(src, dst)                     # same volume: a rename, never copy+delete
                moves.append({"from": str(src), "to": str(dst)})
    after = count_files(ROOT)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    receipts = ROOT / "90_ARCHIVE_AND_RECOVERY" / "31_RECORDS_AND_RETENTION" / "31_RECEIPTS"
    undo_file = receipts / f"FOLDER_GROUPING_UNDO_{stamp}.json"
    undo_file.write_text(json.dumps({"created_at": stamp, "moves": moves, "created_groups": created,
                                     "files_before": before, "files_after": after}, indent=1), encoding="utf-8")
    print(f"moved {len(moves)} folders into {len(created)} groups; files {before} -> {after}")
    print(f"undo: python {Path(__file__).name} --undo \"{undo_file}\"")
    return 0 if before == after else 2


if __name__ == "__main__":
    sys.exit(main())
