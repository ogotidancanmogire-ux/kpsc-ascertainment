import pandas as pd

u = pd.read_csv("union_inventory.tsv", sep="\t", dtype=str)
print("union:", len(u), list(u.columns))

pdm = pd.read_csv("PDG000000012.2588.metadata.tsv", sep="\t",
                  low_memory=False, dtype=str)
bs = [c for c in pdm.columns if "biosample" in c.lower()][0]
print("PD biosample column:", bs)
pdsp = pdm[[bs, "scientific_name"]].drop_duplicates(subset=[bs])
pdsp.columns = ["biosample", "sp_pd"]

ena = pd.read_csv("../kpsc_inventory.tsv", sep="\t", dtype=str)
print("ENA columns:", list(ena.columns))
ena.to_pickle("ena_tmp.pkl")

u = u.merge(pdsp, on="biosample", how="left")
print("\nspecies resolved from PD:", u["sp_pd"].notna().sum(),
      "of", len(u))
print(u["sp_pd"].fillna("UNRESOLVED").value_counts().to_string())
u.to_csv("union_with_species.tsv", sep="\t", index=False)
