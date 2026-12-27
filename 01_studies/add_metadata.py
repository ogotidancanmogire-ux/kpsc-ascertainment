import pandas as pd, glob

m = pd.read_csv("master_table_v5.tsv", sep="\t", dtype=str, low_memory=False)
print("rows:", len(m))

# ENA side
ena = pd.concat([pd.read_csv(f, sep="\t", dtype=str)
                 for f in glob.glob("../reads_*.tsv")], ignore_index=True)
e = (ena[["sample_accession","collection_date","isolation_source","host"]]
       .drop_duplicates("sample_accession"))
e.columns = ["biosample","date_ena","source_ena","host_ena"]

# Pathogen Detection side
pdm = pd.read_csv("../ncbi_check/PDG000000012.2588.metadata.tsv",
                  sep="\t", low_memory=False, dtype=str)
bs = [c for c in pdm.columns if "biosample" in c.lower()][0]
cols = {c.lower(): c for c in pdm.columns}
pick = [cols.get(k) for k in ["collection_date","isolation_source","host"]]
pick = [c for c in pick if c]
p = pdm[[bs]+pick].drop_duplicates(bs)
p.columns = ["biosample"] + [f"{c}_pd" for c in pick]

m = m.merge(e, on="biosample", how="left").merge(p, on="biosample", how="left")

for f in ["collection_date","isolation_source","host"]:
    a = f"{f}_ena" if f"{f}_ena" in m.columns else ("date_ena" if f=="collection_date" else f"source_ena" if f=="isolation_source" else "host_ena")
    b = f"{f}_pd"
    m[f] = m[a].fillna(m[b]) if a in m.columns and b in m.columns else m.get(a, m.get(b))
    n = m[f].replace({"": None, "not collected": None, "missing": None,
                      "not applicable": None, "NA": None, "unknown": None}).notna().sum()
    print(f"{f:20s} populated {n:5d} / {len(m)}  ({100*n/len(m):.1f}%)")

m.to_csv("master_table_v5.tsv", sep="\t", index=False)
