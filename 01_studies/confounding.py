import pandas as pd, numpy as np
from scipy.stats import chi2_contingency
m = pd.read_csv("master_table_v5.tsv", sep="\t")
t = pd.crosstab(m.design, m.selection)
c2, p, dof, _ = chi2_contingency(t)
n = t.values.sum()
v = np.sqrt(c2 / (n * (min(t.shape) - 1)))
print("design x selection: Cramer's V = %.3f  (chi2=%.0f, df=%d, p=%.3g)"
      % (v, c2, dof, p))
for d in ["carriage_survey", "sepsis_cohort"]:
    r = t.loc[d]
    print("%-18s %4d genomes, %5.1f%% in modal selection '%s'"
          % (d, r.sum(), 100.0 * r.max() / r.sum(), r.idxmax()))
s = m[(m.design == "sepsis_cohort") & (m.selection == "unselected")]
g = s.groupby("study_group").esbl.agg(["size", "sum"])
g = g[g["size"] >= 15]
tab = np.array([g["sum"], g["size"] - g["sum"]])
c2, p, dof, _ = chi2_contingency(tab)
print("\nWithin sepsis_cohort + unselected (n=%d, %d studies):" % (s.shape[0], len(g)))
print((100.0 * g["sum"] / g["size"]).round(1).to_string())
print("heterogeneity chi2=%.1f  df=%d  p=%.3g" % (c2, dof, p))
print("range %.1f%% to %.1f%%" % (100.0*(g["sum"]/g["size"]).min(),
                                  100.0*(g["sum"]/g["size"]).max()))
