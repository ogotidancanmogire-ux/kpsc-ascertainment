"""Design the stratified subset test for the read-only records.

The 874 records deposited as reads only have not been assembled. Rather
than claim infeasibility from one connection, this draws a sample
stratified by country and study design, so that download failures,
assembly failures and unattempted records can each be reported with a
denominator per stratum.

Writes:
  subset_strata.tsv  the full country x design tabulation of the 874
  subset_jobs.tsv    the sampled records, ready for the assembly pipeline
Run from the repository root.
"""
import glob
import numpy as np
import pandas as pd

PER_STRATUM = 2          # records sampled per non-empty stratum
SEED = 20261202
COUNTRIES = ["Kenya", "Uganda", "Tanzania", "Ethiopia", "Rwanda"]


def norm_country(v):
    """ENA's country field is free text: 'Kenya: Nairobi', 'Kenya:Nairobi'."""
    s = str(v)
    for c in COUNTRIES:
        if c.lower() in s.lower():
            return c
    return "unknown"


# ---- the read-only records -------------------------------------------
ena = pd.concat([pd.read_csv(f, sep="\t", dtype=str)
                 for f in glob.glob("reads_*.tsv")], ignore_index=True)
ena = ena.drop_duplicates("run_accession") if "run_accession" in ena.columns \
    else ena.drop_duplicates("sample_accession")

mt = pd.read_csv("01_studies/master_table_v4.tsv", sep="\t",
                 low_memory=False)
have = set(mt.biosample.astype(str))
ro = ena[~ena.sample_accession.astype(str).isin(have)].copy()
ro["ctry"] = ro.country.map(norm_country)

# ---- attach study design via the classification -----------------------
cls = pd.read_csv("01_studies/study_classification_v2_final.tsv", sep="\t")
bp2 = cls.drop_duplicates("bioproject").set_index(
    cls.drop_duplicates("bioproject").bioproject.astype(str))
sacc = [c for c in ro.columns if c in ("study_accession",
                                       "secondary_study_accession")]
ro["design"] = "unknown"
ro["study_group"] = np.nan
if sacc:
    key = ro[sacc[0]].astype(str)
    ro["design"] = key.map(bp2.design).fillna("unknown")
    ro["study_group"] = key.map(bp2.study_group)

print("read-only records: %d  (unique BioSamples: %d)"
      % (len(ro), ro.sample_accession.nunique()))
print("matched to a classified study group: %d"
      % int(ro.study_group.notna().sum()))

tab = pd.crosstab(ro.ctry, ro.design)
tab.to_csv("subset_strata.tsv", sep="\t")
print("\n=== Read-only records by country and design ===")
print(tab.to_string())

# ---- draw the sample --------------------------------------------------
rng = np.random.default_rng(SEED)
picks = []
for (c, d), g in ro.groupby(["ctry", "design"]):
    n = min(PER_STRATUM, len(g))
    picks.append(g.sample(n=n, random_state=int(rng.integers(1 << 31))))
samp = pd.concat(picks, ignore_index=True)

print("\n=== Sample ===")
print("strata: %d   sampled records: %d   (%d per stratum, capped at "
      "stratum size)" % (len(picks), len(samp), PER_STRATUM))
print(pd.crosstab(samp.ctry, samp.design).to_string())

# ---- job list for the pipeline ---------------------------------------
cols = {}
for want, opts in [("run", ["run_accession"]),
                   ("sample", ["sample_accession"]),
                   ("ftp", ["fastq_ftp", "submitted_ftp"]),
                   ("layout", ["library_layout"]),
                   ("bases", ["base_count"])]:
    hit = [o for o in opts if o in samp.columns]
    if hit:
        cols[want] = hit[0]
keep = ["run_accession", "sample_accession", "study_accession",
        "library_layout", "ctry", "design", "study_group"]
samp[[c for c in keep if c in samp.columns]].to_csv(
    "subset_sample.tsv", sep="\t", index=False)
print("\nwrote subset_sample.tsv: %d runs" % len(samp))

missing = [k for k in ("run", "sample", "ftp") if k not in cols]
if missing:
    print("no FASTQ paths in reads_*.tsv (missing %s) - run "
          "fetch_subset_ftp.py next" % missing)
else:
    jobs = samp[[cols[k] for k in cols]].copy()
    jobs.columns = list(cols)
    jobs["ctry"] = samp.ctry.values
    jobs["design"] = samp.design.values
    jobs = jobs[jobs.ftp.notna() & (jobs.ftp.astype(str) != "")]
    jobs.to_csv("subset_jobs.tsv", sep="\t", index=False)
    print("\nwrote subset_jobs.tsv: %d records with a FASTQ path "
          "(%d sampled records had none)"
          % (len(jobs), len(samp) - len(jobs)))
    if "bases" in jobs.columns:
        gb = pd.to_numeric(jobs.bases, errors="coerce").sum() / 1e9
        print("total bases to fetch: %.1f Gbp" % gb)
print("\nReport download failures, assembly failures and unattempted "
      "records\nseparately, per stratum. Claim nothing beyond the sampled "
      "records.")
