import pandas as pd
a = pd.read_csv("arch_PRJNA962904_metadata.tsv", sep="\t",
                low_memory=False, dtype=str)
print("TOTAL ARCH RECORDS:", len(a))
print("\n=== geo_loc_name ===")
print(a["geo_loc_name"].fillna("MISSING").value_counts().to_string())
print("\n=== isolation_source (top 25) ===")
print(a["isolation_source"].fillna("MISSING").value_counts().head(25).to_string())
