import pandas as pd, glob, sys
cands = [f for f in glob.glob("PDG*.metadata.tsv") if len(open(f).readline()) > 200]
if not cands:
    sys.exit("No valid PDG metadata file found.")
print("Reading", cands[0])
pdg = pd.read_csv(cands[0], sep="\t", dtype=str, low_memory=False)
print("Total records:", len(pdg))
def find(names):
    for c in pdg.columns:
        if c.lower() in names: return c
    for c in pdg.columns:
        if any(x in c.lower() for x in names): return c
    return None
geo = find(["geo_loc_name","geo","location"])
bs  = find(["biosample_acc","biosample"])
bp  = find(["bioproject_acc","bioproject"])
sci = find(["scientific_name","organism"])
print("Columns ->", geo, bs, bp, sci)
EA = ["Kenya","Ethiopia","Tanzania","Uganda","Rwanda","Burundi","Somalia","South Sudan","Congo"]
ea = pdg[pdg[geo].astype(str).str.contains("|".join(EA), case=False, na=False)].copy()
ea["country"] = ea[geo].astype(str).str.split(":").str[0].str.strip().str.title()
print("\nRAW MATCHES:")
print(ea["country"].value_counts())
KPSC = ["pneumoniae","variicola","quasipneumoniae","quasivariicola","africana"]
EXCL = ["oxytoca","michiganensis","aerogenes","ornithinolytica","terrigena","planticola","grimontii","huaxiensis"]
def is_kpsc(n):
    n = str(n).lower()
    if any(e in n for e in EXCL): return False
    return any(k in n for k in KPSC)
ea = ea[ea[sci].apply(is_kpsc)].drop_duplicates(subset=[bs])
print("\nKpSC DEDUPLICATED BY COUNTRY:")
print(ea["country"].value_counts())
print("TOTAL:", len(ea))
ena = pd.read_csv("../kpsc_inventory.tsv", sep="\t", dtype=str)
ena_bs = set()
for c in ["sample_accession","secondary_sample_accession"]:
    if c in ena.columns: ena_bs |= set(ena[c].dropna())
new = ea[~ea[bs].isin(ena_bs)]
print("\n--- COMPARISON ---")
print("ENA inventory:", len(ena))
print("NCBI PD KpSC EA:", len(ea))
print("Overlap:", len(ea) - len(new))
print("NEW not in ENA:", len(new))
print("\nNEW BY COUNTRY:")
print(new["country"].value_counts())
print("\nNEW BY BIOPROJECT:")
print(new[bp].value_counts().head(20))
ea.to_csv("pd_eastafrica_kpsc.tsv", sep="\t", index=False)
new.to_csv("pd_new_not_in_ena.tsv", sep="\t", index=False)
print("\nDone.")
