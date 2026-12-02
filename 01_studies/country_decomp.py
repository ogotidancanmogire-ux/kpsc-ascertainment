import pandas as pd
from itertools import combinations
from scipy.stats import beta

m = pd.read_csv("master_table_v4.tsv", sep="\t", dtype=str, low_memory=False)
for c in ["esbl","carb","ybt","iuc"]:
    m[c] = m[c].astype(str).str.lower().isin(["true","1"])
EST = ["esbl","carb","ybt"]

def ci(k, n):
    if n == 0: return (0, 100)
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n-k+1)
    hi = 1.0 if k == n else beta.ppf(0.975, k+1, n-k)
    return 100*lo, 100*hi

countries = sorted(m["country"].dropna().unique())
print(f"genotyped genomes: {len(m)}, countries: {countries}\n")

for a, b in combinations(countries, 2):
    sub = m[m["country"].isin([a, b])]
    g = sub.groupby("study_group")["country"].nunique()
    both = g[g > 1].index.tolist()
    xb = m[m["study_group"].isin(both) & m["country"].isin([a, b])]
    na, nb = (xb["country"] == a).sum(), (xb["country"] == b).sum()
    print(f"=== {a} vs {b} ===")
    if na < 10 or nb < 10:
        print(f"  not identifiable: cross-border arms {na} / {nb}"
              f"  (studies: {both if both else 'none'})\n")
        continue
    print(f"  cross-border studies: {both}   arms {na} / {nb}")
    for e in EST:
        A, B = m[m['country']==a], m[m['country']==b]
        full = 100*A[e].mean() - 100*B[e].mean()
        xa, xbb = xb[xb['country']==a], xb[xb['country']==b]
        within = 100*xa[e].mean() - 100*xbb[e].mean()
        loa, hia = ci(int(xa[e].sum()), len(xa))
        lob, hib = ci(int(xbb[e].sum()), len(xbb))
        overlap = not (hia < lob or hib < loa)
        agree = (full > 0) == (within > 0)
        print(f"  {e:5s} full-dataset diff {full:+7.2f}   within-study {within:+7.2f}"
              f"   same sign: {'yes' if agree else 'NO'}"
              f"   CIs overlap: {'yes' if overlap else 'no'}")
    print()
