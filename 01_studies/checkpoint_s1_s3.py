import pandas as pd
from scipy.stats import beta

m = pd.read_csv("master_table_v2.tsv", sep="\t", dtype=str, low_memory=False)
P = "klebsiella_pneumo_complex__"
def has(col):
    s = m[col].fillna("-").str.strip()
    return ~s.isin(["-", "", "nan", "0"])

m["esbl"] = has(P+"amr__Bla_ESBL_acquired")
m["carb"] = has(P+"amr__Bla_Carb_acquired")
m["ybt"]  = has("klebsiella__ybst__Yersiniabactin")
m["clb"]  = has("klebsiella__cbst__Colibactin")
m["iuc"]  = has("klebsiella__abst__Aerobactin")
m["rmp"]  = has("klebsiella__rmst__RmpADC")
m["vir"]  = m[["ybt","clb","iuc","rmp"]].any(axis=1)
m["res"]  = m[["esbl","carb"]].any(axis=1)
m["conv"] = m["res"] & m["vir"]
m["ST"]   = m[P+"mlst__ST"]
m["K"]    = m[P+"kaptive__K_locus"]
m["O"]    = m[P+"kaptive__O_locus"]

def ci(k, n):
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n-k+1)
    hi = 1.0 if k == n else beta.ppf(0.975, k+1, n-k)
    return 100*lo, 100*hi

S1 = m[m["src"] == "ENA"]
S3 = m

print(f"S1 (ENA only) n={len(S1)}   S3 (union) n={len(S3)}\n")
print(f"{'estimate':28s} {'S1 %':>18s} {'S3 %':>18s} {'shift':>8s}  sensitive")
print("-"*90)
for label, col in [("ESBL carriage","esbl"), ("Carbapenemase carriage","carb"),
                   ("Yersiniabactin (ybt)","ybt"), ("Colibactin (clb)","clb"),
                   ("Aerobactin (iuc)","iuc"), ("RmpADC","rmp"),
                   ("Any virulence locus","vir"),
                   ("Resistance-virulence conv.","conv")]:
    a, na = S1[col].sum(), len(S1)
    b, nb = S3[col].sum(), len(S3)
    pa, pb = 100*a/na, 100*b/nb
    la, ha = ci(a, na)
    shift = pb - pa
    sens = "YES" if abs(shift) > (ha-la)/2 else "no"
    print(f"{label:28s} {pa:7.2f} ({la:5.2f}-{ha:5.2f}) "
          f"{pb:7.2f}            {shift:+7.2f}  {sens}")

print("\n--- top 5 STs ---")
t = pd.DataFrame({"S1": S1["ST"].value_counts(normalize=True).mul(100).round(2),
                  "S3": S3["ST"].value_counts(normalize=True).mul(100).round(2)})
print(t.sort_values("S3", ascending=False).head(8).to_string())
print("\nS1 rank order:", list(S1["ST"].value_counts().head(5).index))
print("S3 rank order:", list(S3["ST"].value_counts().head(5).index))

print("\n--- top 5 K loci ---")
k = pd.DataFrame({"S1": S1["K"].value_counts(normalize=True).mul(100).round(2),
                  "S3": S3["K"].value_counts(normalize=True).mul(100).round(2)})
print(k.sort_values("S3", ascending=False).head(6).to_string())

print("\n--- species composition ---")
s = pd.DataFrame({"S1": S1["sp_kleborate"].value_counts(normalize=True).mul(100).round(2),
                  "S3": S3["sp_kleborate"].value_counts(normalize=True).mul(100).round(2)})
print(s.to_string())

m.to_csv("master_table_v3.tsv", sep="\t", index=False)
