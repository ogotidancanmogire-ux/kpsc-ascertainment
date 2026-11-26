import pandas as pd

iso = pd.read_csv("inventory_deduplicated.tsv", sep="\t", dtype=str)

# country: strip sub-national detail, tolerate missing space after colon
iso["country_clean"] = (iso["country"].astype(str)
                        .str.split(":").str[0]
                        .str.strip()
                        .str.title())

# restrict to the Klebsiella pneumoniae species complex
KPSC = ["pneumoniae", "variicola", "quasipneumoniae", "quasivariicola", "africana"]
EXCLUDE = ["oxytoca", "michiganensis", "aerogenes", "ornithinolytica",
           "terrigena", "planticola", "grimontii", "huaxiensis"]

def is_kpsc(name):
    n = str(name).lower()
    if any(e in n for e in EXCLUDE):
        return False
    return any(k in n for k in KPSC)

iso["kpsc"] = iso["scientific_name"].apply(is_kpsc)
kp = iso[iso["kpsc"]].copy()

print("all records:", len(iso))
print("KpSC records:", len(kp))
print("\nISOLATES BY COUNTRY (normalised, KpSC only):")
print(kp.groupby("country_clean").size().sort_values(ascending=False))
print("\nDISTINCT STUDIES PER COUNTRY:")
print(kp.groupby("country_clean")["study_accession"].nunique().sort_values(ascending=False))
print("\nTOP 20 STUDIES:")
top = kp["study_accession"].value_counts().head(20)
print(top)
print("\nLargest study is %.1f%% of the dataset" % (100 * top.iloc[0] / len(kp)))
print("Top 3 studies are %.1f%% of the dataset" % (100 * top.head(3).sum() / len(kp)))
print("\nSTUDY x COUNTRY for the top 10 studies:")
print(pd.crosstab(kp[kp["study_accession"].isin(top.head(10).index)]["study_accession"],
                  kp[kp["study_accession"].isin(top.head(10).index)]["country_clean"]))
print("\nSOURCE BY COUNTRY:")
print(pd.crosstab(kp["country_clean"], kp["source"]))

kp.to_csv("kpsc_inventory.tsv", sep="\t", index=False)
pd.crosstab(kp["country_clean"], kp["year"]).to_csv("kpsc_by_country_year.csv")
pd.crosstab(kp["country_clean"], kp["source"]).to_csv("kpsc_by_country_source.csv")
