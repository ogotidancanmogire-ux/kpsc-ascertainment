import pandas as pd, re

u = pd.read_csv("union_with_species.tsv", sep="\t", dtype=str)
ena = pd.read_csv("../kpsc_inventory.tsv", sep="\t", dtype=str)

e = ena[["biosample", "scientific_name"]].drop_duplicates(subset=["biosample"])
e.columns = ["biosample", "sp_ena"]
u = u.merge(e, on="biosample", how="left")

u["species_raw"] = u["sp_pd"].fillna(u["sp_ena"])
print("still unresolved:", u["species_raw"].isna().sum())

def norm(s):
    if pd.isna(s): return "UNRESOLVED"
    s = re.sub(r"\s+subsp\.?\s+\w+", "", s).strip()
    return s

u["species"] = u["species_raw"].map(norm)
print("\n=== normalised species ===")
print(u["species"].value_counts().to_string())

print("\n=== raw vs normalised category count ===")
print("raw:", u["species_raw"].nunique(), " normalised:", u["species"].nunique())

u.to_csv("union_with_species.tsv", sep="\t", index=False)
print("\nwrote union_with_species.tsv:", len(u), list(u.columns))
