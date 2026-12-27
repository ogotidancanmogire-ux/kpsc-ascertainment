import pandas as pd, numpy as np

rng = np.random.default_rng(42)
m = pd.read_csv("master_table_v5.tsv", sep="\t", dtype=str, low_memory=False)
for c in ["esbl","carb","ybt","iuc"]:
    m[c] = m[c].astype(str).str.lower().isin(["true","1"])
P = "klebsiella_pneumo_complex__"
m["ST"] = m[P+"mlst__ST"]

groups = m["study_group"].dropna().unique()
G, EST, B = len(groups), ["esbl","carb","ybt","iuc"], 200
print(f"study groups: {G}, genomes: {len(m)}, bootstraps per k: {B}\n")

full = {e: 100*m[e].mean() for e in EST}
full_top = m["ST"].value_counts().index[0]

rows = []
for k in list(range(1, min(G, 20))) + list(range(20, G+1, 5)) + [G]:
    if k > G: continue
    vals = {e: [] for e in EST}; tops = []; ns = []
    for _ in range(B):
        pick = rng.choice(groups, size=k, replace=False)
        s = m[m["study_group"].isin(pick)]
        if len(s) == 0: continue
        ns.append(len(s))
        for e in EST: vals[e].append(100*s[e].mean())
        vc = s["ST"].value_counts()
        tops.append(vc.index[0] if len(vc) else None)
    r = {"k_studies": k, "median_genomes": int(np.median(ns))}
    for e in EST:
        v = np.array(vals[e])
        r[f"{e}_lo"] = round(np.percentile(v, 2.5), 2)
        r[f"{e}_hi"] = round(np.percentile(v, 97.5), 2)
        r[f"{e}_width"] = round(np.percentile(v,97.5)-np.percentile(v,2.5), 2)
    r["pct_top_ST_correct"] = round(100*np.mean([t == full_top for t in tops]), 1)
    rows.append(r)

d = pd.DataFrame(rows)
d.to_csv("rarefaction.tsv", sep="\t", index=False)
print(d[["k_studies","median_genomes","esbl_width","carb_width",
         "ybt_width","iuc_width","pct_top_ST_correct"]].to_string(index=False))
print(f"\nfull-dataset values: " + ", ".join(f"{e} {full[e]:.2f}%" for e in EST))
print(f"full-dataset top ST: {full_top}")
