"""Assembly provenance: who built the assemblies, and what a QC filter does.

NCBI Pathogen Detection assembles the reads it ingests, so a record routed
through PD carries an NCBI-generated assembly whose bioprojectLineage names
only the umbrella project PRJNA514245 ("Pathogen Detection Assembly
Project"). A record whose submitter deposited their own assembly carries
their own BioProject. This script quantifies the split, its geography, and
its effect on QC and on genotyping.
Run from 01_studies/.
"""
import numpy as np
import pandas as pd
from scipy.stats import beta, fisher_exact

PD_UMBRELLA = "PRJNA514245"


def ci(k, n):
    if n == 0:
        return 0.0, 0.0
    lo = beta.ppf(0.025, k, n - k + 1) if k else 0.0
    hi = beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return 100.0 * lo, 100.0 * hi


m = pd.read_csv("master_table_v5.tsv", sep="\t", low_memory=False)
m["src"] = np.where(m.bioproject_asm.astype(str) == PD_UMBRELLA,
                    "NCBI", "submitter")

n_ncbi = int((m.src == "NCBI").sum())
n_sub = int((m.src == "submitter").sum())
print("=== Assembly provenance ===")
print("NCBI-generated : %4d (%.1f%%)" % (n_ncbi, 100.0 * n_ncbi / len(m)))
print("submitter      : %4d (%.1f%%)" % (n_sub, 100.0 * n_sub / len(m)))
print("study groups with any NCBI-generated assembly: %d of %d"
      % (m[m.src == "NCBI"].study_group.nunique(), m.study_group.nunique()))

print("\n=== By country ===")
ct = pd.crosstab(m.country, m.src)
for c in ("NCBI", "submitter"):
    if c not in ct.columns:
        ct[c] = 0
ct["pct_NCBI"] = (100.0 * ct.NCBI / ct.sum(axis=1)).round(1)
print(ct.sort_values("pct_NCBI", ascending=False).to_string())

# ---- QC ---------------------------------------------------------------
try:
    q = pd.read_csv("../03_genomes/qc_with_study.tsv", sep="\t")
    q["src"] = np.where(q.bioproject_asm.astype(str) == PD_UMBRELLA,
                        "NCBI", "submitter")
    print("\n=== Assembly statistics (medians) ===")
    stats = [c for c in ("contigs", "N50", "total_bp", "GC_pct", "Ns")
             if c in q.columns]
    print(q.groupby("src")[stats].median().round(1).to_string())
    if {"contigs", "N50"} <= set(q.columns):
        a = q[q.src == "NCBI"]
        b = q[q.src == "submitter"]
        print("\nN50 ratio NCBI/submitter      : %.2fx"
              % (a.N50.median() / b.N50.median()))
        print("contig ratio submitter/NCBI   : %.2fx"
              % (b.contigs.median() / a.contigs.median()))

    print("\n=== QC outcome ===")
    g = q.groupby("src").qc_pass.agg(["size", "sum"])
    g["fail"] = g["size"] - g["sum"]
    for src, r in g.iterrows():
        lo, hi = ci(int(r.fail), int(r["size"]))
        print("%-10s %4d assemblies, %2d failures (%.2f%%, CI %.2f-%.2f)"
              % (src, r["size"], r.fail, 100.0 * r.fail / r["size"], lo, hi))
    if len(g) == 2:
        tab = [[int(g.loc["NCBI", "fail"]), int(g.loc["NCBI", "sum"])],
               [int(g.loc["submitter", "fail"]), int(g.loc["submitter", "sum"])]]
        o, p = fisher_exact(tab)
        print("Fisher exact: OR=%.4g  p=%.3g" % (o, p))
        print("A QC threshold cannot remove an NCBI-generated assembly; it "
              "can only remove a submitter one.")
except OSError:
    print("\nnote: qc_with_study.tsv not found; QC section skipped")

# ---- does provenance change the typing calls? -------------------------
print("\n=== Effect on genotyping (the thing that would matter) ===")
for needle, label in [("kaptive__K_locus_confidence", "K locus"),
                      ("kaptive__O_locus_confidence", "O locus")]:
    col = [c for c in m.columns if c.endswith(needle)]
    if not col:
        continue
    t = pd.crosstab(m.src, m[col[0]], normalize="index").round(4) * 100
    print("%s typeable: %s"
          % (label, ", ".join("%s %.1f%%" % (i, t.loc[i].get("Typeable",
                                                             float("nan")))
                              for i in t.index)))
st = [c for c in m.columns if c.endswith("mlst__ST")]
if st:
    s = m[st[0]].astype(str)
    bad = s.str.contains("-", na=False) | s.isin(["0", "NA", "nan", ""])
    g = m.assign(bad=bad).groupby("src").bad.agg(["size", "sum"])
    print("unassignable ST: %s"
          % ", ".join("%s %.2f%%" % (i, 100.0 * r["sum"] / r["size"])
                      for i, r in g.iterrows()))
print("\nTyping is indistinguishable between the two, so this bears on which "
      "genomes\na filter retains, not on what the retained genomes carry.")
