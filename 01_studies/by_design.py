import pandas as pd
from scipy.stats import beta, fisher_exact
m = pd.read_csv("master_table_v4.tsv", sep="\t")
def ci(k, n):
    lo = beta.ppf(0.025, k, n - k + 1) if k else 0.0
    hi = beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return 100 * lo, 100 * hi
def block(col, strat):
    print("\n=== %s by %s ===" % (col.upper(), strat))
    for d, g in m.groupby(strat):
        n = len(g); k = int(g[col].sum())
        lo, hi = ci(k, n)
        print("%-26s n=%5d  %5.1f%%  (%4.1f-%4.1f)  studies=%d"
              % (str(d)[:26], n, 100.0*k/n, lo, hi, g.study_group.nunique()))
for c in ["esbl", "carb"]:
    block(c, "design")
    block(c, "selection")
print("\n=== ESBL rate by design x selection ===")
p = m.pivot_table(index="design", columns="selection", values="esbl",
                  aggfunc=["size", "mean"])
print(p.round(3).to_string())
big = m.design.value_counts().head(2).index.tolist()
a, b = m[m.design == big[0]], m[m.design == big[1]]
t = [[int(a.esbl.sum()), len(a) - int(a.esbl.sum())],
     [int(b.esbl.sum()), len(b) - int(b.esbl.sum())]]
o, pv = fisher_exact(t)
print("\nFisher %s vs %s: OR=%.2f  p=%.3g" % (big[0], big[1], o, pv))
