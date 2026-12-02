import pandas as pd, glob

KPSC = ["pneumoniae","variicola","quasipneumoniae","quasivariicola","africana"]
def is_kpsc(s):
    s = str(s).lower()
    return any(k in s for k in KPSC)

ena = pd.concat([pd.read_csv(f, sep="\t", dtype=str)
                 for f in glob.glob("../reads_*.tsv")], ignore_index=True)
ena = ena.drop_duplicates("sample_accession")
ena["kpsc"] = ena["scientific_name"].map(is_kpsc)
print("=== ENA, genus-level query ===")
print("total Klebsiella biosamples:", len(ena))
print("KpSC:", ena["kpsc"].sum(), " non-complex:", (~ena["kpsc"]).sum())
print(ena[~ena["kpsc"]]["scientific_name"].value_counts().to_string())

pdm = pd.read_csv("PDG000000012.2588.metadata.tsv", sep="\t",
                  low_memory=False, dtype=str)
bs = [c for c in pdm.columns if "biosample" in c.lower()][0]
geo = [c for c in pdm.columns if "geo_loc" in c.lower()][0]
ea = pdm[pdm[geo].fillna("").str.contains(
    "Kenya|Tanzania|Uganda|Ethiopia|Rwanda", case=False)].drop_duplicates(bs)
ea_k = ea["scientific_name"].map(is_kpsc)
print("\n=== Pathogen Detection, East Africa, all Klebsiella ===")
print("total:", len(ea), " KpSC:", ea_k.sum(), " non-complex:", (~ea_k).sum())
print(ea[~ea_k]["scientific_name"].value_counts().head(10).to_string())

both = set(ena[~ena["kpsc"]]["sample_accession"]) | set(ea[~ea_k][bs])
print(f"\nS6 adds {len(both)} non-complex genomes to the 3,510 union "
      f"({100*len(both)/(3510+len(both)):.1f}% of S6)")
pd.Series(sorted(both), name="biosample").to_csv(
    "s6_noncomplex_accessions.tsv", sep="\t", index=False)
