import pandas as pd, glob

frames = []
for f in glob.glob("reads_*.tsv"):
    df = pd.read_csv(f, sep="\t", dtype=str)
    if len(df):
        frames.append(df)

if not frames:
    raise SystemExit("No reads_*.tsv files found.")

raw = pd.concat(frames, ignore_index=True)

if "secondary_sample_accession" in raw.columns:
    raw["biosample"] = raw["sample_accession"].fillna(raw["secondary_sample_accession"])
else:
    raw["biosample"] = raw["sample_accession"]

iso = raw.drop_duplicates(subset=["biosample"]).copy()
iso["year"] = iso["collection_date"].str.extract(r"(\d{4})")[0].fillna("unknown")

def bucket(s):
    s = str(s).lower()
    if any(k in s for k in ["blood", "csf", "cerebro"]):
        return "human_invasive"
    if any(k in s for k in ["urine", "wound", "sputum", "pus", "swab", "aspirate"]):
        return "human_clinical"
    if any(k in s for k in ["stool", "rectal", "faec", "fecal", "carriage"]):
        return "human_carriage"
    if any(k in s for k in ["cattle", "cow", "poultry", "chicken", "goat", "pig", "animal", "milk"]):
        return "animal"
    if any(k in s for k in ["water", "soil", "sewage", "effluent", "manure", "environment"]):
        return "environment"
    if s in ("nan", "", "missing", "not collected", "not applicable"):
        return "unknown"
    return "other_unclassified"

iso["source"] = iso["isolation_source"].apply(bucket)

print("runs downloaded:", len(raw))
print("isolates after dedup:", len(iso))
print("\nSPECIES AS SUBMITTED:")
print(iso["scientific_name"].value_counts())
print("\nISOLATES BY COUNTRY:")
print(iso.groupby("country").size().sort_values(ascending=False))
print("\nDISTINCT STUDIES PER COUNTRY:")
print(iso.groupby("country")["study_accession"].nunique())
print("\nTOP 15 STUDIES:")
print(iso["study_accession"].value_counts().head(15))
print("\nSOURCE CATEGORIES:")
print(iso["source"].value_counts())
print("\nYEAR RANGE:")
print(iso["year"].value_counts().sort_index())

iso.groupby("country").size().to_csv("by_country.csv")
pd.crosstab(iso["country"], iso["year"]).to_csv("by_country_year.csv")
pd.crosstab(iso["country"], iso["source"]).to_csv("by_country_source.csv")
pd.crosstab(iso["country"], iso["study_accession"]).to_csv("by_country_study.csv")
iso.to_csv("inventory_deduplicated.tsv", sep="\t", index=False)
