import pandas as pd
pd_meta = pd.read_csv("PDG000000012.2588.metadata.tsv", sep="\t",
                      low_memory=False, dtype=str)
arch = pd_meta[pd_meta["bioproject_acc"] == "PRJNA962904"]
print("ARCH records in PD metadata:", len(arch))
for col in ["geo_loc_name", "isolation_source", "host", "collection_date"]:
    if col in arch.columns:
        print("\n---", col, "---")
        print(arch[col].fillna("MISSING").value_counts().head(20))
arch.to_csv("arch_PRJNA962904_metadata.tsv", sep="\t", index=False)
