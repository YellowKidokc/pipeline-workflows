import os, shutil

prod_root = r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION"
road1_dir = os.path.join(prod_root, "ROAD_01_THE_OPERATOR_ARGUMENT")
meq_dir = os.path.join(prod_root, "00_MASTER_EQUATION_SUBSTRATE")
canon_dir = os.path.join(prod_root, "80_CANON_AND_GOVERNANCE")
sys_dir = os.path.join(prod_root, "90_SYSTEM_AND_AI_OPS")

print("1. Populating ROAD_01_THE_OPERATOR_ARGUMENT from 10_MIM_MIM...")
mim_src = os.path.join(prod_root, "02_THE_PHYSICS_AND_LAWS", "10_MIM_MIM")
if os.path.exists(mim_src):
    for item in os.listdir(mim_src):
        src_item = os.path.join(mim_src, item)
        # Sort into the 3 registers
        if "AUDIT" in item or item.endswith(".zip") or "Kimi" in item or "hopscotch" in item:
            dst_item = os.path.join(road1_dir, "04_BACKSIDE", item)
        elif "MANIFEST" in item or "SKILLS" in item:
            dst_item = os.path.join(road1_dir, "02_THE_LONG_PIECE", item)
        else:
            dst_item = os.path.join(road1_dir, "01_ACADEMIC_ARM", item)
            
        if not os.path.exists(dst_item):
            if os.path.isdir(src_item):
                shutil.copytree(src_item, dst_item)
            else:
                shutil.copy2(src_item, dst_item)
    print("Road 1 populated successfully!")

print("2. Populating 00_MASTER_EQUATION_SUBSTRATE from MEQ and TENLAWS...")
meq_srcs = [
    ("04_MEQ_The-10-Laws-of-Theophysics", "01_MEQ_DOSSIERS"),
    ("05_TENLAWS_Ten-Laws-Full-Treatment", "02_TEN_LAWS_TREATMENT"),
    ("06_NODRIFT_No-Drift-Law-Synthesis", "03_NO_DRIFT_SYNTHESIS")
]
for src_folder, dst_sub in meq_srcs:
    src_p = os.path.join(prod_root, "02_THE_PHYSICS_AND_LAWS", src_folder)
    dst_p = os.path.join(meq_dir, dst_sub)
    if os.path.exists(src_p) and not os.path.exists(dst_p):
        shutil.copytree(src_p, dst_p)
        print(f"  Copied {src_folder} -> {dst_sub}")

print("3. Populating 80_CANON_AND_GOVERNANCE...")
master_excel = r"C:\Users\David\Documents\faiththruphysics.com\MASTER_CLASSIFICATION_SHEET.xlsx"
if os.path.exists(master_excel):
    shutil.copy2(master_excel, os.path.join(canon_dir, "MASTER_CLASSIFICATION_SHEET.xlsx"))
    print("  Copied MASTER_CLASSIFICATION_SHEET.xlsx to Canon & Governance")

desktop_synth = os.path.join(os.path.expanduser("~/Desktop"), "THEOPHYSICS_ARCHITECTURE_AND_NAMING_SYNTHESIS.md")
if os.path.exists(desktop_synth):
    shutil.copy2(desktop_synth, os.path.join(canon_dir, "THEOPHYSICS_ARCHITECTURE_AND_NAMING_SYNTHESIS.md"))

print("Foundational setup complete!")
