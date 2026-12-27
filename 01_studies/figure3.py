"""Figure 3 - Resistance prevalence is set by selection, not epidemiology.

a  carbapenemase prevalence by selection stratum (exact CIs)
b  ESBL prevalence by selection stratum (exact CIs)
c  design x selection composition, showing the two are aliased
Run from 01_studies/.
"""
from _style import *
from scipy.stats import chi2_contingency

m = load()
m["selection"] = m.selection.fillna("unclear")
m["design"] = m.design.fillna("unknown")

MIN_N = 10

# Short forms for the selection strata. The full names are long enough
# that panel b's tick labels run into panel a's plot area.
SHORT = {
    "unselected":                  "unselected",
    "unclear":                     "unclear",
    "ESBL_selected":               "ESBL",
    "MDR_selected":                "MDR",
    "carbapenem_selected":         "carbapenem",
    "colistin_selected":           "colistin",
    "ESBL_and_FQ_selected":        "ESBL+FQ",
    "ESBL_and_4GC_selected":       "ESBL+4GC",
    "ESBL_carbapenemase_selected": "ESBL+carb",
    "lineage_selected_ST147":      "ST147 lineage",
    "not_applicable":              "n/a",
}
def short(s):
    return SHORT.get(s, s.replace("_", " "))

fig = plt.figure(figsize=(7.2, 5.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.25],
                      hspace=0.5, wspace=0.70)

# ---- a / b. prevalence by selection ----------------------------------
for j, (outcome, title) in enumerate(
        [("carb", "a  Carbapenemase by selection"),
         ("esbl", "b  ESBL by selection")]):
    ax = fig.add_subplot(gs[0, j])
    t = rate_table(m, "selection", outcome, min_n=MIN_N)
    lab = ["%s (n=%d)" % (short(s), n)
           for s, n in zip(t.selection, t.n)]
    cols = [FOCAL if s == "unselected" else OTHER for s in t.selection]
    forest(ax, lab, t.pct.values, t.lo.values, t.hi.values,
           colors=cols, xlabel="% of genomes")
    ax.set_xlim(-2, 102)
    ax.set_title(title)
    span = t.pct.max() / max(t[t.pct > 0].pct.min(), 1e-9)
    print("%s: %.1f%% to %.1f%% (%.0f-fold among non-zero strata), strata n>=%d"
          % (outcome, t.pct.min(), t.pct.max(), span, MIN_N))

# ---- c. design x selection aliasing ----------------------------------
axc = fig.add_subplot(gs[1, :])
ct = pd.crosstab(m.design, m.selection)
keep_d = ct.sum(axis=1) >= 20
keep_s = ct.sum(axis=0) >= 10
ct = ct.loc[keep_d, keep_s]
row = ct.div(ct.sum(axis=1), axis=0) * 100.0

im = axc.imshow(row.values, cmap="Blues", vmin=0, vmax=100,
                aspect="auto")
axc.set_xticks(np.arange(row.shape[1]))
axc.set_xticklabels([short(s).replace(" ", "\n") for s in row.columns],
                    fontsize=6)
axc.set_yticks(np.arange(row.shape[0]))
axc.set_yticklabels([s.replace("_", " ") for s in row.index], fontsize=7)
for i in range(row.shape[0]):
    for j in range(row.shape[1]):
        v = row.values[i, j]
        if v >= 1:
            axc.text(j, i, "%.0f" % v, ha="center", va="center",
                     fontsize=6,
                     color="white" if v > 55 else META)
for sp in axc.spines.values():
    sp.set_visible(False)
cb = fig.colorbar(im, ax=axc, fraction=0.025, pad=0.015)
cb.set_label("% of that design's genomes", fontsize=7)
cb.ax.tick_params(labelsize=6)

c2, p, dof, _ = chi2_contingency(pd.crosstab(m.design, m.selection))
n = len(m)
v = np.sqrt(c2 / (n * (min(pd.crosstab(m.design, m.selection).shape) - 1)))
axc.set_title("c  Design and selection are aliased "
              "(Cramer's V = %.2f)" % v)
save(fig, "figure3")
print("Cramer's V = %.3f  chi2=%.0f  df=%d" % (v, c2, dof))
