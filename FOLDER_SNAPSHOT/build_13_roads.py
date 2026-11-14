import os, sys, shutil, json

prod_root = r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION"
master_obsidian = r"C:\Users\David\Documents\faiththruphysics.com\.obsidian"

# Define the Master Exterior Layout
target_vaults = [
    ("00_MASTER_EQUATION_SUBSTRATE", "The Unified Equation, 10 Laws & Physical-Spiritual Substrate"),
    ("ROAD_01_THE_OPERATOR_ARGUMENT", "MIM 22-Step Unbroken Chain to the External Good Operator"),
    ("ROAD_02_THE_CROWN_JUSTICE_MERCY", "Law 5: Justice (alpha=1) + Mercy (alpha=0) at the Cross"),
    ("ROAD_03_GRACE_AND_TERMINUS_SUI", "The Pharisee Function & Lindblad Negentropic Grace"),
    ("ROAD_04_MORAL_CONSERVATION_NOETHER", "Weak Force Parity Breaking + Noether Atonement Tensor"),
    ("ROAD_05_THE_FRUITS_DERIVATION", "Yukawa Potential Minimum & Galatians 5 Strong Force Physics"),
    ("ROAD_06_THE_FOUR_CAPACITIES", "Anthropic Receiver: Math, Logic, Conscience, Language"),
    ("ROAD_07_THE_ACCOMMODATION_PROOF", "Shannon Channel Capacity & Monotonically Non-Decreasing Revelation"),
    ("ROAD_08_QEC_AND_REDEMPTION", "Quantum Error Correction Isomorphism; Ancilla = Christ"),
    ("ROAD_09_THE_HISTORICAL_ROUTE", "Habermas Minimal Facts, Black Saturday & Step-Function Christology"),
    ("ROAD_10_THE_COHERENCE_FIELD", "Law 10: Christ IS Coherence (chi); Decoherence is Derivative"),
    ("ROAD_11_THE_SHANNON_BASE_LAYER", "Information Base Layer: Truth as Signal, Sin as Noise"),
    ("ROAD_12_THE_FIVE_CONCESSIONS", "The Structural Case for God from Atheist Concessions"),
    ("ROAD_13_SALVATION_PHASE_TRANSITION", "Bose-Einstein Condensate 12-Stage Soteriology Isomorphism"),
    ("80_CANON_AND_GOVERNANCE", "Master Classification Sheet, Ratified Truth Ledger & Axiom Ballots"),
    ("90_SYSTEM_AND_AI_OPS", "Pipeline Workflows, CPEL Station, Registries & Tools")
]

print("1. Creating exterior folders and standard 3-register subdirectories...")
for vname, desc in target_vaults:
    vpath = os.path.join(prod_root, vname)
    os.makedirs(vpath, exist_ok=True)
    
    # If it is one of the 13 roads, create the 3 registers + backside
    if vname.startswith("ROAD_"):
        for sub in ["01_ACADEMIC_ARM", "02_THE_LONG_PIECE", "03_THE_STORIES", "04_BACKSIDE"]:
            os.makedirs(os.path.join(vpath, sub), exist_ok=True)
            
    # Write a clean README in each road
    readme_path = os.path.join(vpath, f"00_{vname}_README.md")
    if not os.path.exists(readme_path):
        with open(readme_path, "w", encoding="utf-8") as rf:
            rf.write(f"# {vname}\n**{desc}**\n\n## The Three Registers\n"
                     "- `01_ACADEMIC_ARM`: Peer-reviewed papers, Lean 4 proofs, equations, CPEL scorecards.\n"
                     "- `02_THE_LONG_PIECE`: The unbroken monograph / walkout treatise.\n"
                     "- `03_THE_STORIES`: Narrative chapters, accessible articles, human drama.\n"
                     "- `04_BACKSIDE`: Datasets, audio, figures, raw notes (__ attachments).\n")

print("2. Populating .obsidian configuration in every single vault...")
def sync_obsidian(dst_obs):
    os.makedirs(dst_obs, exist_ok=True)
    for item in os.listdir(master_obsidian):
        s_item = os.path.join(master_obsidian, item)
        d_item = os.path.join(dst_obs, item)
        if os.path.isdir(s_item):
            if not os.path.exists(d_item):
                shutil.copytree(s_item, d_item)
        else:
            if not os.path.exists(d_item) or os.path.getmtime(s_item) > os.path.getmtime(d_item):
                shutil.copy2(s_item, d_item)

for vname, _ in target_vaults:
    vpath = os.path.join(prod_root, vname)
    sync_obsidian(os.path.join(vpath, ".obsidian"))

print("All vaults populated with .obsidian successfully!")
