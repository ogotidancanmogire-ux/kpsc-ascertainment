import pandas as pd

m = pd.read_csv("../01_studies/master_table_v0.tsv", sep="\t",
                low_memory=False, dtype=str)
unclear = m[m["selection"] == "unclear"]["study"].dropna().unique()
print("unclear projects:", len(unclear))

pdm = pd.read_csv("PDG000000012.2588.metadata.tsv", sep="\t",
                  low_memory=False, dtype=str)
bp = [c for c in pdm.columns if "bioproject" in c.lower()][0]

ESBL = "blaCTX-M|blaSHV-12|blaTEM-52"
CARB = "blaNDM|blaOXA-48|blaKPC|blaVIM|blaIMP"

rows = []
for p in unclear:
    s = pdm[pdm[bp] == p]
    n_union = (m["study"] == p).sum()
    if len(s) == 0:
        rows.append({"bioproject": p, "n_union": n_union, "n_pd": 0})
        continue
    g = s["AMR_genotypes"].fillna("")
    rows.append({
        "bioproject": p,
        "n_union": n_union,
        "n_pd": len(s),
        "pct_esbl":  round(100*g.str.contains(ESBL, case=False, regex=True).mean(), 1),
        "pct_carb":  round(100*g.str.contains(CARB, case=False, regex=True).mean(), 1),
        "pct_either": round(100*g.str.contains(ESBL+"|"+CARB, case=False, regex=True).mean(), 1),
        "top_source": s["isolation_source"].fillna("NA").str.lower().value_counts().index[0],
    })

r = pd.DataFrame(rows).sort_values("n_union", ascending=False)
r.to_csv("unclear_genotype_screen.tsv", sep="\t", index=False)
print(r.to_string(index=False))
