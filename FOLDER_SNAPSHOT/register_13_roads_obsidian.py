import os, json, hashlib, time, shutil

appdata = os.environ.get("APPDATA", "")
obs_json_path = os.path.join(appdata, "obsidian", "obsidian.json")

with open(obs_json_path, "r", encoding="utf-8") as f:
    config = json.load(f)

vaults = config.get("vaults", {})
path_to_id = {v["path"].lower(): k for k, v in vaults.items() if "path" in v}

prod_root = r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION"
new_vault_names = [
    "00_MASTER_EQUATION_SUBSTRATE",
    "ROAD_01_THE_OPERATOR_ARGUMENT",
    "ROAD_02_THE_CROWN_JUSTICE_MERCY",
    "ROAD_03_GRACE_AND_TERMINUS_SUI",
    "ROAD_04_MORAL_CONSERVATION_NOETHER",
    "ROAD_05_THE_FRUITS_DERIVATION",
    "ROAD_06_THE_FOUR_CAPACITIES",
    "ROAD_07_THE_ACCOMMODATION_PROOF",
    "ROAD_08_QEC_AND_REDEMPTION",
    "ROAD_09_THE_HISTORICAL_ROUTE",
    "ROAD_10_THE_COHERENCE_FIELD",
    "ROAD_11_THE_SHANNON_BASE_LAYER",
    "ROAD_12_THE_FIVE_CONCESSIONS",
    "ROAD_13_SALVATION_PHASE_TRANSITION",
    "80_CANON_AND_GOVERNANCE",
    "90_SYSTEM_AND_AI_OPS"
]

now_ts = int(time.time() * 1000)

for vname in new_vault_names:
    vp = os.path.join(prod_root, vname)
    norm_p = vp.lower()
    if norm_p not in path_to_id:
        vid = hashlib.sha256(vp.encode("utf-8")).hexdigest()[:16]
        vaults[vid] = {
            "path": vp,
            "ts": now_ts,
            "open": False
        }
        print(f"Registered new vault: {vname} (id: {vid})")

# Ensure master production root is open
master_id = path_to_id.get(prod_root.lower())
if master_id:
    vaults[master_id]["open"] = True

with open(obs_json_path, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)

print("Obsidian vault switcher updated successfully!")
