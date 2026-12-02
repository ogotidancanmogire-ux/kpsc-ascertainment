"""S6: how many records does a name-based retrieval wrongly discard?

Compares the archive's submitted species name against the Kleborate call
for every record outside the complex that could be genotyped, and reports
the three buckets: checked and misannotated, checked and correct, and
uncheckable because no assembly exists.

Run from ncbi_check/ after s6_fetch.sh and Kleborate.
"""
import glob
import pandas as pd
from scipy.stats import beta

KPSC = ["pneumoniae", "variicola", "quasipneumoniae",
        "quasivariicola", "africana"]
KLEB_OUT = "s6_kleborate.txt"


def is_kpsc(name):
    n = str(name).lower()
    return any(k in n for k in KPSC)


def ci(k, n):
    if n == 0:
        return 0.0, 0.0
    lo = beta.ppf(0.025, k, n - k + 1) if k else 0.0
    hi = beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return 100.0 * lo, 100.0 * hi


s6 = pd.read_csv("s6_noncomplex_accessions.tsv", sep="\t")
s6["biosample"] = s6.biosample.astype(str)
amap = pd.read_csv("s6_assembly_map.tsv", sep="\t")
amap["biosample"] = amap.biosample.astype(str)
amap = amap[amap.accession.astype(str).str.match(r"GC[AF]_")]

# archive name per biosample, from the ENA genus-level query
ena = pd.concat([pd.read_csv(f, sep="\t", dtype=str)
                 for f in glob.glob("../reads_*.tsv")], ignore_index=True)
ena = ena.drop_duplicates("sample_accession")
arch = dict(zip(ena.sample_accession.astype(str), ena.scientific_name))

# --- Kleborate calls, from this run plus the already-genotyped ones ------
calls = {}
try:
    k = pd.read_csv(KLEB_OUT, sep="\t", low_memory=False)
    sp = [c for c in k.columns if c.endswith("species__species")]
    sp = sp[0] if sp else [c for c in k.columns if "species" in c][0]
    name_col = k.columns[0]
    for _, r in k.iterrows():
        calls[str(r[name_col]).split(".")[0]] = r[sp]
    print("Kleborate calls read from %s: %d" % (KLEB_OUT, len(calls)))
except OSError:
    print("note: %s not found; reporting only previously genotyped records"
          % KLEB_OUT)

acc2bs = dict(zip(amap.accession.astype(str), amap.biosample))
by_bs = {}
for acc, call in calls.items():
    for a, b in acc2bs.items():
        if a.split(".")[0] == acc:
            by_bs[b] = call

# previously genotyped, from the main table
mt = pd.read_csv("../01_studies/master_table_v4.tsv", sep="\t",
                 low_memory=False)
prev = mt[mt.biosample.astype(str).isin(set(s6.biosample))]
for _, r in prev.iterrows():
    by_bs.setdefault(str(r.biosample), r.sp_kleborate)

# --- the three buckets ---------------------------------------------------
checked = [b for b in s6.biosample if b in by_bs]
unchecked = [b for b in s6.biosample if b not in by_bs]
mis = [b for b in checked if is_kpsc(by_bs[b])]

n, kk = len(checked), len(mis)
lo, hi = ci(kk, n)
print()
print("=== S6: records whose archive name falls outside the KpSC ===")
print("total                        : %d" % len(s6))
print("genotyped                    : %d" % n)
print("  of which actually KpSC     : %d (%.1f%%, CI %.1f-%.1f)"
      % (kk, 100.0 * kk / n if n else 0, lo, hi))
print("not genotypable, no assembly : %d" % len(unchecked))
print()
print("archive name -> Kleborate call, for the genotyped records:")
rows = [{"archive": arch.get(b, "unknown"), "kleborate": by_bs[b],
         "kpsc": is_kpsc(by_bs[b])} for b in checked]
t = pd.DataFrame(rows)
if len(t):
    print(t.groupby(["archive", "kleborate"]).size()
          .sort_values(ascending=False).to_string())
    print()
    print("misannotation rate by archive name:")
    print(t.groupby("archive").kpsc.agg(["size", "sum"])
          .assign(pct=lambda d: (100.0 * d["sum"] / d["size"]).round(1))
          .sort_values("size", ascending=False).to_string())
if n:
    extra = round(len(s6) * kk / n)
    print()
    print("If the %d uncheckable records misannotate at the same rate, a "
          "name-based\nretrieval discards about %d genuine KpSC genomes "
          "from this region." % (len(unchecked), extra))
t.to_csv("s6_results.tsv", sep="\t", index=False)
print("\nwrote s6_results.tsv")
