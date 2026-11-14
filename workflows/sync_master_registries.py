import os
import sys
import time
import shutil
import hashlib
import json
from pathlib import Path

# Paths configuration
tracked_xlsx = [
    Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION\MIM_Math-Is-Moral\02_DATA_AND_REGISTRY\MASTER_CLASSIFICATION_SHEET.xlsx"),
    Path(r"C:\Users\David\Documents\faiththruphysics.com\Master Folder\02_DATA_AND_REGISTRY\MASTER_CLASSIFICATION_SHEET.xlsx"),
    Path(r"C:\Users\David\Documents\faiththruphysics.com\Master Folder\MASTER_CLASSIFICATION_SHEET.xlsx"),
]

tracked_csv = [
    Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION\MIM_Math-Is-Moral\02_DATA_AND_REGISTRY\PROPOSED_REGISTRY_MASTER.csv"),
    Path(r"C:\Users\David\Documents\faiththruphysics.com\Master Folder\PROPOSED_REGISTRY_MASTER.csv"),
    Path(r"C:\Users\David\Documents\faiththruphysics.com\Master Folder\02_DATA_AND_REGISTRY\PROPOSED_REGISTRY_MASTER.csv")
]

def file_hash(path: Path) -> str:
    if not path.exists():
        return ""
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            while chunk := f.read(65536):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return ""

def sync_all():
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Checking synchronization state across master sheets...")
    
    # 1. Sync XLSX
    existing_xlsx = [p for p in tracked_xlsx if p.exists() and not p.name.startswith("~$")]
    if existing_xlsx:
        # Find latest modified
        latest_xlsx = max(existing_xlsx, key=lambda p: p.stat().st_mtime)
        latest_hash = file_hash(latest_xlsx)
        print(f"  Latest XLSX: {latest_xlsx.name} (Modified: {time.ctime(latest_xlsx.stat().st_mtime)})")
        
        for target in tracked_xlsx:
            if target != latest_xlsx:
                target_hash = file_hash(target)
                if target_hash != latest_hash:
                    try:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(str(latest_xlsx), str(target))
                        print(f"  -> Synced XLSX to: {target.parent.name}/{target.name}")
                    except Exception as e:
                        print(f"  Could not sync {target.name}: {e}")

    # 2. Sync CSV
    existing_csv = [p for p in tracked_csv if p.exists()]
    if existing_csv:
        latest_csv = max(existing_csv, key=lambda p: p.stat().st_mtime)
        latest_hash = file_hash(latest_csv)
        print(f"  Latest CSV: {latest_csv.name} (Modified: {time.ctime(latest_csv.stat().st_mtime)})")
        
        for target in tracked_csv:
            if target != latest_csv:
                target_hash = file_hash(target)
                if target_hash != latest_hash:
                    try:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(str(latest_csv), str(target))
                        print(f"  -> Synced CSV to: {target.parent.name}/{target.name}")
                    except Exception as e:
                        print(f"  Could not sync {target.name}: {e}")

    print("Sync check complete.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--watch":
        print("Starting continuous live watcher (polling every 3s)... Press Ctrl+C to exit.")
        while True:
            try:
                sync_all()
                time.sleep(3)
            except KeyboardInterrupt:
                break
    else:
        sync_all()
