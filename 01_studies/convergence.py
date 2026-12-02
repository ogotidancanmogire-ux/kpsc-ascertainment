import pandas as pd
from scipy.stats import beta

m = pd.read_csv("master_table_v3.tsv", sep="\t", dtype=str, low_memory=False)
for c in ["esbl","carb","ybt","clb","iuc","rmp","vir","res"]:
    m[c] = m[c].astype(str).str.lower().isin(["true","1"])

m["conv_loose"]  = m["res"] & m["vir"]
m["conv_strict"] = m["carb"] & (m["iuc"] | m["rmp"])

def ci(k, n):
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n-k+1)
    hi = 1.0 if k == n else beta.ppf(0.975, k+1, n-k)
    return 100*lo, 100*hi

def line(label, s):
    k, n = int(s.sum()), len(s)
    lo, hi = ci(k, n)
    print(f"{label:32s} {k:5d}/{n:5d}  {100*k/n:6.2f}%  ({lo:5.2f}-{hi:5.2f})")

S1 = m[m["src"] == "ENA"]
print("=== S3 (union) ===")
line("loose: ESBL/carb + any virulence", m["conv_loose"])
line("strict: carb + iuc or rmpADC",     m["conv_strict"])
print("\n=== S1 (ENA only) ===")
line("loose",  S1["conv_loose"])
line("strict", S1["conv_strict"])

print("\n=== strict, by selection stratum ===")
for sel, g in m.groupby(m["selection"].fillna("unassigned")):
    if len(g) >= 30: line(sel, g["conv_strict"])

print("\n=== strict, by country ===")
for c, g in m.groupby(m["country"].fillna("NA")):
    if len(g) >= 30: line(c, g["conv_strict"])

print("\n--- components ---")
for lbl, col in [("carbapenemase","carb"), ("aerobactin iuc","iuc"),
                 ("rmpADC","rmp"), ("ybt","ybt")]:
    line(lbl, m[col])

m.to_csv("master_table_v3.tsv", sep="\t", index=False)
