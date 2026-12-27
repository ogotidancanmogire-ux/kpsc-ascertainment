import pandas as pd

m = pd.read_csv("master_table_v5.tsv", sep="\t", dtype=str, low_memory=False)
for c in ["esbl","carb","ybt","clb","iuc","rmp"]:
    m[c] = m[c].astype(str).str.lower().isin(["true","1"])
m["conv"] = m["carb"] & (m["iuc"] | m["rmp"])
P = "klebsiella_pneumo_complex__"
m["ST"] = m[P+"mlst__ST"]; m["K"] = m[P+"kaptive__K_locus"]

BAD = ["", "not collected", "missing", "not applicable", "NA", "unknown",
       "Not collected", "not provided", "none", "-"]
def ok(col):
    return ~m[col].fillna("").str.strip().isin(BAD)
complete = ok("collection_date") & ok("isolation_source") & ok("host")

S = {
 "S1 ENA only":           m["src"] == "ENA",
 "S2 PD only":            m["src"] != "ENA",
 "S3 union":              pd.Series(True, index=m.index),
 "S7 K. pneumoniae only": m["sp_kleborate"] == "Klebsiella pneumoniae",
 "S8 complete metadata":  complete,
}

rows = []
for name, mask in S.items():
    s = m[mask]
    rows.append({"strategy": name, "n": len(s),
      "studies": s["study_group"].nunique(),
      "ESBL_%": round(100*s["esbl"].mean(),2),
      "carb_%": round(100*s["carb"].mean(),2),
      "ybt_%":  round(100*s["ybt"].mean(),2),
      "iuc_%":  round(100*s["iuc"].mean(),2),
      "conv_%": round(100*s["conv"].mean(),2),
      "top_ST": s["ST"].value_counts().index[0] if len(s) else "-"})
r = pd.DataFrame(rows)
print(r.to_string(index=False))
r.to_csv("strategy_panel.tsv", sep="\t", index=False)

print("\n--- top-5 ST ranking ---")
for name, mask in S.items():
    print(f"{name:23s}", list(m[mask]["ST"].value_counts().head(5).index))

print("\n--- what S8 drops, by study group ---")
print(m[~complete]["study_group"].value_counts().head(10).to_string())
print("\n--- what S8 drops, by country ---")
print(m[~complete]["country"].value_counts().to_string())
