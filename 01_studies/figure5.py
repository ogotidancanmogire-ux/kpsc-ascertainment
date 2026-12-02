"""Figure 5 - Headline quantities are definition- and composition-driven.

a  convergence prevalence under three published definitions
b  selection composition differs completely between countries
c  each country's genomes are dominated by one or two depositors, so
   no country-pair contrast is identifiable
Run from 01_studies/.
"""
from _style import *

m = load()
m["selection"] = m.selection.fillna("unclear")
m["country"] = m.country.fillna("unknown")

fig = plt.figure(figsize=(7.2, 6.0))
gs = fig.add_gridspec(3, 1, height_ratios=[0.85, 1.05, 1.0], hspace=0.85)

# ---- a. convergence definitions --------------------------------------
axa = fig.add_subplot(gs[0])
defs = [c for c in ["conv_A", "conv_B", "conv_C", "conv"]
        if c in m.columns]
rows = []
for c in defs:
    n = len(m)
    k = int(m[c].fillna(0).astype(float).sum())
    lo, hi = ci(k, n)
    rows.append((c, 100.0 * k / n, lo, hi, k))
r = pd.DataFrame(rows, columns=["d", "pct", "lo", "hi", "k"])
r = r.sort_values("pct")
forest(axa, ["%s (k=%d)" % (d, k) for d, k in zip(r.d, r.k)],
       r.pct.values, r.lo.values, r.hi.values,
       colors=[FOCAL] * len(r), xlabel="% of genomes convergent")
axa.set_xscale("symlog", linthresh=0.05)
axa.set_xlim(0, 100)
axa.set_title("a  Convergence prevalence under competing definitions")
if len(r) > 1 and r.pct.min() > 0:
    print("convergence spans %.3f%% to %.2f%% (%.0f-fold)"
          % (r.pct.min(), r.pct.max(), r.pct.max() / r.pct.min()))

# ---- b. selection composition by country -----------------------------
axb = fig.add_subplot(gs[1])
ct = pd.crosstab(m.country, m.selection)
ct = ct[ct.sum(axis=1) >= 20]
frac = ct.div(ct.sum(axis=1), axis=0) * 100.0
cols = [c for c in frac.columns if frac[c].max() >= 2]
frac = frac[cols]
SHORT = {"ESBL_carbapenemase_selected": "ESBL+carb",
         "ESBL_and_FQ_selected": "ESBL+FQ",
         "ESBL_selected": "ESBL", "MDR_selected": "MDR",
         "carbapenem_selected": "carbapenem",
         "colistin_selected": "colistin",
         "lineage_selected_ST147": "ST147",
         "not_applicable": "n/a"}
left = np.zeros(len(frac))
for i, c in enumerate(frac.columns):
    axb.barh(np.arange(len(frac)), frac[c].values, left=left,
             color=OI[i % len(OI)], height=0.7,
             label=SHORT.get(c, c.replace("_", " ")), zorder=2)
    left += frac[c].values
axb.set_yticks(np.arange(len(frac)))
axb.set_yticklabels(frac.index)
axb.set_xlim(0, 100)
axb.set_xlabel("% of that country's genomes")
axb.legend(frameon=False, fontsize=6, ncol=len(frac.columns),
           loc="upper left", bbox_to_anchor=(0, -0.34),
           handlelength=1.0, handletextpad=0.35, columnspacing=0.9)
axb.set_title("b  Selection composition by country")

# ---- c. depositor dominance ------------------------------------------
axc = fig.add_subplot(gs[2])
rows = []
for c, d in m.groupby("country"):
    if len(d) < 20:
        continue
    vc = d.study_group.value_counts()
    rows.append({"country": c, "n": len(d), "studies": len(vc),
                 "top1": 100.0 * vc.iloc[0] / len(d),
                 "top2": 100.0 * vc.iloc[:2].sum() / len(d)})
dd = pd.DataFrame(rows).sort_values("top1")
y = np.arange(len(dd))
axc.barh(y, dd.top2, color=OTHER, height=0.7, zorder=2,
         label="largest two study groups")
axc.barh(y, dd.top1, color=FOCAL, height=0.7, zorder=3,
         label="largest study group")
axc.set_yticks(y)
axc.set_yticklabels(["%s (n=%d, %d stud%s)"
                     % (c, n, s, "y" if s == 1 else "ies")
                     for c, n, s in zip(dd.country, dd.n, dd.studies)])
axc.set_xlim(0, 100)
axc.set_xlabel("% of that country's genomes")
axc.legend(frameon=False, fontsize=7, loc="lower right")
axc.set_title("c  Each country's corpus is dominated by one or two "
              "depositors")
save(fig, "figure5")
print(dd.round(1).to_string(index=False))
