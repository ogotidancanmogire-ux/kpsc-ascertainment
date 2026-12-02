import pandas as pd, glob, urllib.request, io, time

m = pd.read_csv("01_studies/master_table_v1.tsv", sep="\t", dtype=str, low_memory=False)
m["has_assembly"] = m["has_assembly"].astype(str).str.lower().isin(["true","1"])
need = set(m[~m["has_assembly"]]["biosample"].dropna())
print("read-only records:", len(need))

reads = pd.concat([pd.read_csv(f, sep="\t", dtype=str)
                   for f in glob.glob("reads_*.tsv")], ignore_index=True)
sub = reads[reads["sample_accession"].isin(need)]
print("matched in ENA read files:", sub["sample_accession"].nunique(),
      "samples /", len(sub), "runs")

studies = sorted(sub["study_accession"].dropna().unique())
print("studies to query:", len(studies))

F = "run_accession,sample_accession,fastq_ftp,fastq_bytes,read_count,base_count,library_layout"
rows = []
for i, s in enumerate(studies, 1):
    url = (f"https://www.ebi.ac.uk/ena/portal/api/filereport?"
           f"accession={s}&result=read_run&fields={F}&format=tsv")
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            t = pd.read_csv(io.StringIO(r.read().decode()), sep="\t", dtype=str)
        rows.append(t)
    except Exception as e:
        print(f"  {s}: FAILED {e}")
    if i % 10 == 0: print(f"  {i}/{len(studies)}")
    time.sleep(0.3)

f = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
f.to_csv("01_studies/readonly_fastq_report.tsv", sep="\t", index=False)
f = f[f["sample_accession"].isin(need)]
print("\nENA records for our samples:", len(f))

f["has_fastq"] = f["fastq_ftp"].fillna("").str.len() > 0
print("with downloadable FASTQ:", f["has_fastq"].sum(), "of", len(f))
f["gb"] = pd.to_numeric(f["fastq_bytes"].fillna("0").str.split(";").str[0],
                        errors="coerce").fillna(0) / 1e9
print(f"total download: {f['gb'].sum():.1f} GB")
print("\nlibrary layout:", f["library_layout"].value_counts().to_dict())
print("samples with no FASTQ:", f[~f["has_fastq"]]["sample_accession"].nunique())
