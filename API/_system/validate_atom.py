"""
ATOM_CONTRACT_v1 Validator
Sits at every stage boundary. PASS = advance. FAIL = QUARANTINE.
Usage: python validate_atom.py path/to/paper.json
       python validate_atom.py path/to/folder/
"""
import json, sys, os
from pathlib import Path

SCHEMA_PATH = Path(__file__).parent / "ATOM_CONTRACT_v1.schema.json"

VALID_TYPES = ["CLAIM","EVIDENCE","PROOF","BRIDGE","LEAN","AUDIT"]
VALID_PREDS = ["FORMAL","EMPIRICAL","HISTORICAL_TEXTUAL","PHILOSOPHICAL","THEOLOGICAL","INTERPRETIVE_ANALOGICAL","STRUCTURAL","UNRESOLVED"]
VALID_ELIG = ["ELIGIBLE_FOR_REVIEW","REVISION_REQUIRED","SPLIT_REQUIRED","BLOCKED"]
VALID_CANON = ["ADMITTED","CANDIDATE","OPEN","RETIRED","PENDING"]
REQ_FIELDS = ["id","uuid","type","role","predicate","why","claim","summary","bridge","verification","negative","eligibility","kill","canon","graph","receipts","coverage","strength","deps","source","counter","history"]

ROLE_MAP = {
    "CLAIM": ["AXIOM","PRIMITIVE_ROOT","PREMISE","THESIS","INFERENCE","FRAMEWORK"],
    "EVIDENCE": ["SOURCE_TEXT","ILLUSTRATION","DATA_POINT"],
    "PROOF": ["FORMAL_RECEIPT","Z3_RECEIPT"],
    "BRIDGE": ["STRUCTURAL_BRIDGE","CANDIDATE_BRIDGE","DECLARED_DESTINATION"],
    "LEAN": ["LEAN_THEOREM","LEAN_FILE"],
    "AUDIT": ["KILL_CONDITION","ADVERSARIAL_TEST","CREW_AUDIT"],
}

def validate_file(filepath):
    errors = []
    try:
        with open(filepath, encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        return str(filepath), [f"Cannot read: {e}"], []

    if data.get("schema_version") != "theophysics-atom/2.0":
        errors.append("schema_version must be theophysics-atom/2.0")
    for k in ["schema_version","series","paper","series_stats","objects"]:
        if k not in data:
            errors.append(f"Missing required key: {k}")

    seen_ids, seen_uuids = set(), set()
    for i, obj in enumerate(data.get("objects", [])):
        oid = obj.get("id", f"obj[{i}]")
        for f in REQ_FIELDS:
            if f not in obj:
                errors.append(f"{oid}: missing field \"{f}\"")
        if oid in seen_ids:
            errors.append(f"{oid}: DUPLICATE ID")
        seen_ids.add(oid)
        uuid = obj.get("uuid","")
        if uuid in seen_uuids:
            errors.append(f"{oid}: DUPLICATE uuid")
        seen_uuids.add(uuid)
        t = obj.get("type","")
        if t not in VALID_TYPES:
            errors.append(f"{oid}: invalid type \"{t}\"")
        p = obj.get("predicate","")
        if p not in VALID_PREDS:
            errors.append(f"{oid}: invalid predicate \"{p}\"")
        role = obj.get("role","")
        allowed = ROLE_MAP.get(t, [])
        if allowed and role not in allowed:
            errors.append(f"{oid}: role \"{role}\" invalid for type \"{t}\"")
        e = obj.get("eligibility","")
        if e not in VALID_ELIG:
            errors.append(f"{oid}: invalid eligibility \"{e}\"")
        c = obj.get("canon","")
        if c not in VALID_CANON:
            errors.append(f"{oid}: invalid canon \"{c}\"")
        if t == "BRIDGE" and obj.get("bridge") == "N/A":
            errors.append(f"{oid}: BRIDGE must have a bridge grade")
        cov = obj.get("coverage", 0)
        if not (0 <= cov <= 1):
            errors.append(f"{oid}: coverage {cov} out of [0,1]")
        g = obj.get("graph", {})
        for gk in ["blast","degree","up","down","depth","articulation","between"]:
            if gk not in g:
                errors.append(f"{oid}: graph missing \"{gk}\"")
        if "[SLOT:" in obj.get("claim",""):
            errors.append(f"{oid}: WARNING — placeholder slot")

    warnings = [e for e in errors if "WARNING" in e]
    blockers = [e for e in errors if "WARNING" not in e]
    return str(filepath), blockers, warnings

def main():
    if len(sys.argv) < 2:
        print("Usage: python validate_atom.py <file.json | folder/>")
        sys.exit(2)
    target = Path(sys.argv[1])
    files = sorted(target.glob("*.json")) if target.is_dir() else [target] if target.is_file() else []
    if not files:
        print(f"Not found: {target}")
        sys.exit(2)
    total_errors = 0
    for fp in files:
        name, blockers, warnings = validate_file(fp)
        if blockers:
            print(f"\n✗ FAIL: {name}")
            for b in blockers: print(f"  {b}")
            total_errors += len(blockers)
        elif warnings:
            print(f"\n⚠ WARN: {name}")
            for w in warnings: print(f"  {w}")
        else:
            print(f"\n✓ PASS: {name}")
    print(f"\n{'='*60}\nFiles: {len(files)} | Errors: {total_errors} | {'QUARANTINE' if total_errors else 'CLEAR'}")
    sys.exit(1 if total_errors else 0)

if __name__ == "__main__":
    main()
