#!/usr/bin/env python3
r"""
universal_media_suite.py
=============================================================================
Universal Folder Creator, Standard Renamer, and Media Auto-Sorter
Location: D:\GitHub\pipeline-workflows\AUTOFOLDER\universal_media_suite.py
=============================================================================
Author: Antigravity & David Lowe
Capabilities:
  1. Interactive Folder Batch Generator:
     - Creates numbered or custom folders (e.g., 20 papers, 10 chapters)
     - Scaffolds standardized media subfolders (audio, video, pictures, pdf, podcasts, tts)
     - Supports saving & loading custom folder layout presets.
  2. Smart Renamer:
     - Normalizes messy NotebookLM and browser download filenames to match the Topic/Paper.
     - Distinguishes Explainer videos, Deep Dives, Debates, Slide Decks, and Frame images.
  3. Auto-Sorter:
     - Routes normalized files into designated subfolders.
     - Strictly quarantines / rejects raw .srt subtitle files.
=============================================================================
"""

import os
import sys
import re
import json
import shutil
import hashlib
import argparse
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PRESETS_FILE = BASE_DIR / "presets.json"

DEFAULT_PRESETS = {
    "default": {
        "description": "Standard Theophysics / NotebookLM Media Architecture",
        "subfolders": ["audio", "video", "pictures", "pdf", "podcasts", "tts"],
        "manifest": True,
        "manifest_filename": "00_MEDIA_MANIFEST.md",
        "srt_policy": "quarantine"
    },
    "minimal": {
        "description": "Minimal Media Setup (Audio, Video, Docs)",
        "subfolders": ["audio", "video", "docs"],
        "manifest": False,
        "manifest_filename": "",
        "srt_policy": "quarantine"
    },
    "research_deep": {
        "description": "Comprehensive Research & Lab Setup",
        "subfolders": ["01_MANUSCRIPT", "02_RESEARCH_NOTES", "03_MEDIA", "04_DATA", "05_EXPORTS"],
        "manifest": True,
        "manifest_filename": "README.md",
        "srt_policy": "quarantine"
    }
}

def load_presets() -> dict:
    if not PRESETS_FILE.exists():
        save_presets(DEFAULT_PRESETS)
        return DEFAULT_PRESETS
    try:
        with open(PRESETS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Ensure default is always present
            for k, v in DEFAULT_PRESETS.items():
                if k not in data:
                    data[k] = v
            return data
    except Exception as e:
        print(f"[!] Warning reading presets.json ({e}), reverting to defaults.", flush=True)
        return DEFAULT_PRESETS

def save_presets(presets: dict) -> None:
    with open(PRESETS_FILE, "w", encoding="utf-8") as f:
        json.dump(presets, f, indent=2)

def generate_manifest(folder_path: Path, preset_info: dict) -> None:
    fname = preset_info.get("manifest_filename", "00_MEDIA_MANIFEST.md")
    if not fname:
        return
    manifest_path = folder_path / fname
    if manifest_path.exists():
        return
        
    subfolders_desc = "\n".join([f"- `{sub}/`: Designated storage for {sub} assets." for sub in preset_info.get("subfolders", [])])
    content = f"""# {folder_path.name} — Media & Asset Manifest

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Container Preset: {preset_info.get('description', 'Standard')}

### Subfolder Routing:
{subfolders_desc}

> **Core Policy:** Keep text sources in pure Markdown (`.md`). Never ingest raw subtitle files (`.srt`).
"""
    manifest_path.write_text(content, encoding="utf-8")

def create_folders_interactive():
    presets = load_presets()
    print("\n" + "="*60, flush=True)
    print("        INTERACTIVE FOLDER GENERATOR", flush=True)
    print("="*60, flush=True)

    # 1. Target directory
    default_base = r"c:\Users\David\Documents\faiththruphysics.com\Master Folder\03_RESEARCH_ARCHIVE"
    target_input = input(f"Base folder location [Enter for default: {default_base}]: ").strip()
    target_base = Path(target_input) if target_input else Path(default_base)
    target_base.mkdir(parents=True, exist_ok=True)

    # 2. Preset choice
    print("\nAvailable Presets:")
    preset_keys = list(presets.keys())
    for idx, k in enumerate(preset_keys, 1):
        print(f"  [{idx}] {k} — {presets[k]['description']}")
    p_choice = input(f"Select preset [1-{len(preset_keys)}, Enter for 1 (default)]: ").strip()
    selected_preset_key = preset_keys[int(p_choice)-1] if p_choice.isdigit() and 1 <= int(p_choice) <= len(preset_keys) else "default"
    active_preset = presets[selected_preset_key]

    # 3. Mode: Custom names vs Numbered batch
    print("\nBatch Creation Mode:")
    print("  [1] Numbered sequence (e.g. MIM_01, MIM_02, ... or Chapter_01...)")
    print("  [2] Comma-separated or single custom folder name(s)")
    m_choice = input("Select mode [1/2, Enter for 1]: ").strip()

    created_folders = []

    if m_choice == "2":
        names_input = input("Enter folder name(s) separated by commas: ").strip()
        names = [n.strip() for n in names_input.split(",") if n.strip()]
        for name in names:
            fpath = target_base / name
            fpath.mkdir(parents=True, exist_ok=True)
            for sub in active_preset["subfolders"]:
                (fpath / sub).mkdir(parents=True, exist_ok=True)
            if active_preset.get("manifest"):
                generate_manifest(fpath, active_preset)
            created_folders.append(fpath)
    else:
        prefix = input("Enter prefix/pattern [e.g. MIM or Paper, Enter for 'Folder']: ").strip() or "Folder"
        count_input = input("How many folders to create? [e.g. 20, Enter for 10]: ").strip()
        count = int(count_input) if count_input.isdigit() else 10
        start_input = input("Starting number? [Enter for 1]: ").strip()
        start = int(start_input) if start_input.isdigit() else 1
        
        for i in range(start, start + count):
            name = f"{prefix}_{i:02d}"
            fpath = target_base / name
            fpath.mkdir(parents=True, exist_ok=True)
            for sub in active_preset["subfolders"]:
                (fpath / sub).mkdir(parents=True, exist_ok=True)
            if active_preset.get("manifest"):
                generate_manifest(fpath, active_preset)
            created_folders.append(fpath)

    print(f"\n[✓] Successfully created {len(created_folders)} folders in: {target_base}", flush=True)
    for cf in created_folders[:5]:
        print(f"    - {cf.name}", flush=True)
    if len(created_folders) > 5:
        print(f"    ... and {len(created_folders)-5} more", flush=True)

    # Offer to save custom preset if user modified anything
    save_custom = input("\nDo you want to save a new custom preset for future runs? [y/N]: ").strip().lower()
    if save_custom == 'y':
        preset_name = input("Enter a short identifier for this preset: ").strip()
        if preset_name:
            subfolders_str = input("Enter subfolders separated by commas [e.g. audio,video,pdf,podcasts,pictures,tts]: ").strip()
            subfolders = [s.strip() for s in subfolders_str.split(",") if s.strip()] or active_preset["subfolders"]
            presets[preset_name] = {
                "description": f"Custom preset: {preset_name}",
                "subfolders": subfolders,
                "manifest": True,
                "manifest_filename": "00_MEDIA_MANIFEST.md",
                "srt_policy": "quarantine"
            }
            save_presets(presets)
            print(f"[✓] Saved custom preset '{preset_name}' to presets.json", flush=True)

def auto_rename_and_sort(target_folder: Path, topic_name: str = None, move_files: bool = True):
    if not target_folder.exists():
        print(f"[ERROR] Target folder not found: {target_folder}", flush=True)
        return

    presets = load_presets()
    preset = presets.get("default")
    
    # Ensure media subfolders exist
    for sub in preset["subfolders"]:
        (target_folder / sub).mkdir(parents=True, exist_ok=True)
    srt_quarantine = target_folder / "_SRT_QUARANTINE"

    # Infer topic name if not provided
    if not topic_name:
        topic_name = target_folder.name
        # Clean prefix like MIM_01_Objective-Truth -> MIM_01
        topic_name = re.sub(r'^[0-9]+[_\-]', '', topic_name)

    print(f"\n[*] Scanning & Sorting folder: {target_folder.name}", flush=True)
    print(f"[*] Topic Label: {topic_name}", flush=True)

    # Collect files in root of folder or in staging
    items = [f for f in target_folder.iterdir() if f.is_file()]
    slide_image_counter = 1
    actions = []

    for fpath in items:
        fname = fpath.name
        ext = fpath.suffix.lower()
        fname_lower = fname.lower()

        # Never rename manifest or readmes
        if fname.startswith("00_") or fname.lower() in ["readme.md", "manifest.md"]:
            continue

        # Policy 1: SRT Quarantining
        if ext == ".srt":
            srt_quarantine.mkdir(exist_ok=True)
            dest = srt_quarantine / fname
            shutil.move(str(fpath), str(dest))
            print(f"  [QUARANTINED SRT] {fname} -> _SRT_QUARANTINE/", flush=True)
            actions.append({"file": fname, "action": "QUARANTINED_SRT", "dest": str(dest)})
            continue

        # Identify Asset Type & Build Standardized Name
        target_sub = None
        standard_name = fname

        if ext in [".mp4", ".webm", ".mkv", ".mov"]:
            target_sub = "video"
            standard_name = f"{topic_name} - Explainer [Video]{ext}"

        elif ext in [".m4a", ".mp3", ".wav"]:
            # Check if it's NotebookLM podcast or TTS
            if any(k in fname_lower for k in ["deep dive", "dd_", "deepdive"]):
                target_sub = "podcasts"
                standard_name = f"{topic_name} - Deep Dive [Podcast]{ext}"
            elif any(k in fname_lower for k in ["debate", "d_"]):
                target_sub = "podcasts"
                standard_name = f"{topic_name} - Debate [Podcast]{ext}"
            elif any(k in fname_lower for k in ["ax_gi", "tts", "narration", "clean_tts"]):
                target_sub = "tts"
                standard_name = f"{topic_name} - Studio Narration [TTS]{ext}"
            else:
                target_sub = "audio"
                standard_name = f"{topic_name} - Audio{ext}"

        elif ext == ".pdf":
            target_sub = "pdf"
            if "slide" in fname_lower or "deck" in fname_lower:
                standard_name = f"{topic_name} - Slide Deck.pdf"
            elif "report" in fname_lower or "whitepaper" in fname_lower:
                standard_name = f"{topic_name} - Report.pdf"
            else:
                standard_name = f"{topic_name} - Document.pdf"

        elif ext in [".webp", ".png", ".jpg", ".jpeg", ".svg"]:
            target_sub = "pictures"
            # Format slide images cleanly
            standard_name = f"{topic_name} - Slide_{slide_image_counter:02d}{ext}"
            slide_image_counter += 1

        elif ext == ".md":
            # Keep markdown in folder root, but standardize if it's a raw transcript
            if "transcript" in fname_lower:
                standard_name = f"{topic_name} - Transcript.md"
            target_sub = None # Keep in root

        # Execute Rename and Move
        if target_sub:
            dest_dir = target_folder / target_sub
            dest_file = dest_dir / standard_name
            # Avoid collision
            if dest_file.exists() and dest_file != fpath:
                stem = dest_file.stem
                standard_name = f"{stem}_{int(datetime.now().timestamp()) % 10000}{ext}"
                dest_file = dest_dir / standard_name

            if move_files:
                shutil.move(str(fpath), str(dest_file))
                print(f"  [SORTED] {fname} --> {target_sub}/{standard_name}", flush=True)
            else:
                shutil.copy2(str(fpath), str(dest_file))
                print(f"  [COPIED] {fname} --> {target_sub}/{standard_name}", flush=True)
            actions.append({"file": fname, "action": "SORTED", "dest": str(dest_file)})

        elif ext == ".md" and standard_name != fname:
            dest_file = target_folder / standard_name
            if move_files:
                shutil.move(str(fpath), str(dest_file))
                print(f"  [RENAMED] {fname} --> {standard_name}", flush=True)
            actions.append({"file": fname, "action": "RENAMED", "dest": str(dest_file)})

    print(f"[✓] Operation complete on {target_folder.name}: {len(actions)} files processed.\n", flush=True)

def intake_from_downloads(target_folder: Path, topic_name: str = None):
    downloads = Path(r"C:\Users\David\Downloads")
    if not downloads.exists():
        print(f"[!] Downloads directory not found: {downloads}", flush=True)
        return

    print(f"[*] Scanning Downloads for NotebookLM & Media exports...", flush=True)
    # Check top-level files in downloads
    media_exts = {".mp4", ".webm", ".m4a", ".mp3", ".wav", ".pdf", ".webp", ".png", ".jpg", ".srt"}
    candidates = [f for f in downloads.iterdir() if f.is_file() and f.suffix.lower() in media_exts]

    if not candidates:
        print("    No new media files found directly in Downloads.", flush=True)
        return

    print(f"    Found {len(candidates)} media files in Downloads. Pulling into {target_folder.name}...")
    for f in candidates:
        dest = target_folder / f.name
        shutil.move(str(f), str(dest))

    # Now run auto_rename_and_sort
    auto_rename_and_sort(target_folder, topic_name=topic_name, move_files=True)

def interactive_menu():
    while True:
        print("\n" + "="*65, flush=True)
        print("     THEOPHYSICS UNIVERSAL FOLDER & MEDIA MANAGER (AUTOFOLDER)", flush=True)
        print("="*65, flush=True)
        print("  [1] Create Folders (Interactive Generator - Numbered or Custom)")
        print("  [2] Auto-Rename & Sort Folder (Standardize media names & organize)")
        print("  [3] Pull & Ingest Latest Downloads into a Folder")
        print("  [4] Harvest Clean Markdown Transcripts (Skip all SRTs)")
        print("  [5] Manage Presets (View or create new folder layout profiles)")
        print("  [6] Exit")
        print("="*65, flush=True)

        choice = input("Select an option [1-6]: ").strip()

        if choice == "1":
            create_folders_interactive()
        elif choice == "2":
            folder_str = input("Enter path of the folder to rename & sort: ").strip()
            if folder_str:
                folder_path = Path(folder_str.strip('\"\''))
                topic = input("Enter standard Topic/Paper name (or press Enter to infer from folder): ").strip()
                auto_rename_and_sort(folder_path, topic_name=topic or None)
        elif choice == "3":
            folder_str = input("Enter target folder to receive downloads: ").strip()
            if folder_str:
                folder_path = Path(folder_str.strip('\"\''))
                topic = input("Enter Topic/Paper name (or press Enter to infer): ").strip()
                intake_from_downloads(folder_path, topic_name=topic or None)
        elif choice == "4":
            src = input("Enter source transcripts folder: ").strip()
            dst = input("Enter target research folder: ").strip()
            if src and dst:
                from manage_media_and_transcripts import harvest_markdown_transcripts
                harvest_markdown_transcripts(Path(src.strip('\"\'')), Path(dst.strip('\"\'')))
        elif choice == "5":
            presets = load_presets()
            print("\nCurrent Presets:")
            for k, v in presets.items():
                print(f"  • {k}: {v['description']}")
                print(f"    Subfolders: {v['subfolders']}")
            input("\nPress Enter to return to menu...")
        elif choice == "6":
            print("Exiting. Good luck with your publications!", flush=True)
            break
        else:
            print("[!] Invalid option, please enter 1 to 6.")

def main():
    parser = argparse.ArgumentParser(description="Universal Folder Creator & Media Sorter")
    parser.add_argument("--interactive", action="store_true", help="Launch interactive menu")
    parser.add_argument("--create-batch", type=str, help="Target directory for batch creation")
    parser.add_argument("--count", type=int, default=10, help="Number of folders to create")
    parser.add_argument("--prefix", type=str, default="Folder", help="Prefix for folder names")
    parser.add_argument("--preset", type=str, default="default", help="Preset name to use")
    parser.add_argument("--sort-folder", type=str, help="Folder path to auto-rename and sort")
    parser.add_argument("--topic", type=str, help="Topic name to use for standardized renaming")
    parser.add_argument("--intake-downloads", type=str, help="Target folder to pull Downloads into")

    args = parser.parse_args()

    if args.interactive or len(sys.argv) == 1:
        interactive_menu()
    elif args.create_batch:
        target_base = Path(args.create_batch)
        presets = load_presets()
        preset = presets.get(args.preset, presets["default"])
        for i in range(1, args.count + 1):
            fpath = target_base / f"{args.prefix}_{i:02d}"
            fpath.mkdir(parents=True, exist_ok=True)
            for sub in preset["subfolders"]:
                (fpath / sub).mkdir(parents=True, exist_ok=True)
            if preset.get("manifest"):
                generate_manifest(fpath, preset)
        print(f"[✓] Created {args.count} folders in {target_base}")
    elif args.sort_folder:
        auto_rename_and_sort(Path(args.sort_folder), topic_name=args.topic)
    elif args.intake_downloads:
        intake_from_downloads(Path(args.intake_downloads), topic_name=args.topic)

if __name__ == "__main__":
    main()
