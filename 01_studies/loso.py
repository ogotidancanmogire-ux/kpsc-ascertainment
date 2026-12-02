import pandas as pd
from scipy.stats import beta

m = pd.read_csv("master_table_v4.tsv", sep="\t", dtype=str, low_memory=False)
for c in ["esbl","carb","ybt","clb","iuc","rmp"]:
    m[c] = m[c].astype(str).str.lower().isin(["true","1"])
m["conv"] = m["carb"] & (m["iuc"] | m["rmp"])
P = "klebsiella_pneumo_complex__"
m["ST"] = m[P+"mlst__ST"]

EST = ["esbl","carb","ybt","iuc","conv"]
def ci_width(k, n):
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n-k+1)
    hi = 1.0 if k == n else beta.ppf(0.975, k+1, n-k)
    return 100*(hi-lo)

full = {e: 100*m[e].mean() for e in EST}
w    = {e: ci_width(int(m[e].sum()), len(m)) for e in EST}
full_rank = list(m["ST"].value_counts().head(5).index)
print("full dataset:", {k: round(v,2) for k,v in full.items()})
print("top-5 ST:", full_rank, "\n")

rows = []
for g, sub in m.groupby("study_group"):
    rest = m[m["study_group"] != g]
    if len(rest) == 0: continue
    r = {"study_group": g, "n": len(sub)}
    for e in EST:
        r[e] = round(100*rest[e].mean() - full[e], 2)
        r[e+"_exceeds_CI"] = abs(100*rest[e].mean() - full[e]) > w[e]/2
    nr = list(rest["ST"].value_counts().head(5).index)
    r["rank_changes"] = sum(1 for a,b in zip(full_rank, nr) if a != b)
    r["top_ST_changes"] = nr[0] != full_rank[0]
    rows.append(r)

d = pd.DataFrame(rows).sort_values("n", ascending=False)
d.to_csv("loso_results.tsv", sep="\t", index=False)

print("=== shift in each estimate when a study is removed (top 12 by size) ===")
print(d[["study_group","n"]+EST].head(12).to_string(index=False))

print("\n=== studies whose removal moves an estimate beyond its CI half-width ===")
inf = d[[c for c in d.columns if c.endswith("_exceeds_CI")]].any(axis=1)
print(d[inf][["study_group","n"]+EST].to_string(index=False))

print("\n=== studies whose removal changes the top-ranked ST ===")
print(d[d["top_ST_changes"]][["study_group","n"]].to_string(index=False))
print("\nstudies changing any of the top-5 ranks:",
      (d["rank_changes"] > 0).sum(), "of", len(d))
