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
gs = fig.add_gridspec(3, 1, height_ratios=[1.0, 1.05, 1.0], hspace=0.85)

# ---- a. convergence definitions --------------------------------------
# master_table_v5 carries only `conv` (the narrowest definition), so the
# three published readings are computed here from their components.
axa = fig.add_subplot(gs[0])
for c in ["esbl", "carb", "ybt", "clb", "iuc", "rmp"]:
    m[c] = m[c].fillna(0).astype(float).astype(bool)
DEFS = [
    ("D1  ESBL/carb + ybt/clb/iuc/rmp",
     (m.esbl | m.carb) & (m.ybt | m.clb | m.iuc | m.rmp)),
    ("D2  ESBL/carb + iuc/rmpADC",
     (m.esbl | m.carb) & (m.iuc | m.rmp)),
    ("D3  carbapenemase + iuc/rmpADC",
     m.carb & (m.iuc | m.rmp)),
]
n = len(m)
rows = []
for lab, mask in DEFS:
    k = int(mask.sum())
    lo, hi = ci(k, n)
    rows.append((lab, 100.0 * k / n, lo, hi, k))
r = pd.DataFrame(rows, columns=["d", "pct", "lo", "hi", "k"])
forest(axa, ["%s  (k=%d)" % (d, k) for d, k in zip(r.d, r.k)],
       r.pct.values, r.lo.values, r.hi.values,
       colors=[FOCAL] * len(r), xlabel="% of genomes convergent")
axa.set_xscale("log")
axa.set_xlim(0.03, 100)
axa.tick_params(axis="y", labelsize=6.5)
axa.set_title("a  Convergence under three published definitions, "
              "same %d genomes" % n)
print("convergence: " + "; ".join("%s k=%d (%.3f%%)"
      % (d.split()[0], k, p) for d, k, p in zip(r.d, r.k, r.pct)))
if r.k.iloc[0] and r.k.iloc[-1]:
    print("span D1/D3: %.0f-fold" % (r.k.iloc[0] / r.k.iloc[-1]))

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
