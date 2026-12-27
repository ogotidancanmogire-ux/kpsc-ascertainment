import pandas as pd, numpy as np

m = pd.read_csv("master_table_v5.tsv", sep="\t", dtype=str, low_memory=False)
P = "klebsiella_pneumo_complex__"
m["ST"] = m[P+"mlst__ST"]

def simpson(s):
    c = s.value_counts().values
    n = c.sum()
    return 1 - (c*(c-1)).sum()/(n*(n-1)) if n > 1 else np.nan

rows = []
for g, s in m.groupby("study_group"):
    if len(s) < 10: continue
    vc = s["ST"].value_counts()
    rows.append({"study_group": g, "n": len(s), "n_ST": s["ST"].nunique(),
                 "top_ST": vc.index[0], "top_ST_n": int(vc.iloc[0]),
                 "top_ST_pct": round(100*vc.iloc[0]/len(s), 1),
                 "simpson_D": round(simpson(s["ST"]), 3)})
d = pd.DataFrame(rows).sort_values("top_ST_pct", ascending=False)
d.to_csv("clonality.tsv", sep="\t", index=False)
print(d.to_string(index=False))

cl = d[d["top_ST_pct"] >= 50]
print(f"\nstudy groups >=50% single ST: {len(cl)} of {len(d)}")
print(f"genomes in those groups: {cl['n'].sum()} of {len(m)} "
      f"({100*cl['n'].sum()/len(m):.1f}%)")
print(f"\nwhole dataset Simpson diversity: {simpson(m['ST']):.3f}")
