"""Figure 4 - Conditioning on design and selection removes none of the
disagreement between studies.

a  forest of ESBL prevalence across studies inside one homogeneous
   stratum (sepsis_cohort + unselected)
b  leave-one-study-out: which ST ranks first, and at what prevalence
c  study-level rarefaction: ST richness is governed by study count
Run from 01_studies/.
"""
from _style import *
from scipy.stats import chi2_contingency

rng = np.random.default_rng(20261202)
m = load()
ST = col(m, "mlst__ST")
m["selection"] = m.selection.fillna("unclear")
m["design"] = m.design.fillna("unknown")

fig = plt.figure(figsize=(7.2, 6.2))
gs = fig.add_gridspec(3, 1, height_ratios=[1.05, 1.0, 0.95], hspace=0.62)

# ---- a. within-stratum heterogeneity ---------------------------------
axa = fig.add_subplot(gs[0])
MIN_STUDY_N = 15
# Use the pre-specified stratum when it carries enough studies,
# otherwise the largest (design, selection) cell that does.
best, best_t = None, None
for (d_, s_), d in m.groupby(["design", "selection"]):
    tt = rate_table(d, "study_group", "esbl", min_n=MIN_STUDY_N)
    if len(tt) < 3:
        continue
    if best_t is None or tt.n.sum() > best_t.n.sum():
        best, best_t = (d_, s_), tt
pref = m[(m.design == "sepsis_cohort") & (m.selection == "unselected")]
pref_t = rate_table(pref, "study_group", "esbl", min_n=MIN_STUDY_N)
if len(pref_t) >= 3:
    s, t, stratum = pref, pref_t, ("sepsis_cohort", "unselected")
elif best_t is not None:
    stratum = best
    s = m[(m.design == best[0]) & (m.selection == best[1])]
    t = best_t
else:
    raise SystemExit("no (design, selection) stratum has 3+ studies "
                     "with n>=%d" % MIN_STUDY_N)
print("panel a stratum: %s + %s" % stratum)
lab = ["%s (n=%d)" % (g, n) for g, n in zip(t.study_group, t.n)]
forest(axa, lab, t.pct.values, t.lo.values, t.hi.values,
       colors=[FOCAL] * len(t), xlabel="% ESBL")
pooled = 100.0 * s.esbl.fillna(0).astype(float).mean()
axa.axvline(pooled, color=META, lw=0.9, ls="--", zorder=1)
axa.text(pooled, len(t) - 0.35, " pooled %.1f%%" % pooled,
         fontsize=6, color=META, va="top")
axa.set_xlim(0, 100)
tab = np.array([t.k.values, (t.n - t.k).values])
c2, p, dof, _ = chi2_contingency(tab)
axa.set_title("a  %s + %s: %d studies, "
              "$\\chi^2$=%.0f, df=%d, p=%.1e"
              % (stratum[0].replace("_", " "),
                 stratum[1].replace("_", " "), len(t), c2, dof, p))

# ---- b. leave-one-study-out ------------------------------------------
axb = fig.add_subplot(gs[1])
sub = m[m[ST].notna()].copy()
sub[ST] = sub[ST].astype(str)
groups = sorted(sub.study_group.dropna().unique())
res = []
for g in groups:
    d = sub[sub.study_group != g]
    vc = d[ST].value_counts()
    if vc.empty:
        continue
    res.append({"left_out": g, "top": vc.index[0],
                "pct": 100.0 * vc.iloc[0] / len(d)})
full = sub[ST].value_counts()
res.append({"left_out": "(none)", "top": full.index[0],
            "pct": 100.0 * full.iloc[0] / len(sub)})
r = pd.DataFrame(res)
tops = list(pd.unique(r.top))
cmap = {t_: OI[i % len(OI)] for i, t_ in enumerate(tops)}
order = r.sort_values("pct").reset_index(drop=True)
axb.scatter(np.arange(len(order)), order.pct,
            c=[cmap[t_] for t_ in order.top], s=14, zorder=3)
axb.set_xticks([])
axb.set_xlabel("each point = one study group removed, "
               "ordered by resulting prevalence")
axb.set_ylabel("prevalence of\nrank-1 ST (%)")
for t_ in tops:
    lbl = str(t_)
    if not lbl.upper().startswith("ST"):
        lbl = "ST" + lbl
    axb.plot([], [], "o", ms=5, color=cmap[t_], label=lbl)
axb.legend(frameon=False, ncol=min(3, len(tops)), fontsize=7,
           loc="upper left", handletextpad=0.3, columnspacing=1.0)
axb.margins(y=0.22)
axb.set_title("b  Leave-one-study-out: identity of the leading lineage")
print("LOSO: %d distinct rank-1 STs across %d leave-outs; prevalence "
      "%.2f-%.2f%%" % (len(tops), len(r), r.pct.min(), r.pct.max()))

# ---- c. study-level rarefaction --------------------------------------
axc = fig.add_subplot(gs[2])
by_study = {g: d[ST].astype(str).tolist()
            for g, d in sub.groupby("study_group")}
keys = list(by_study)
K = len(keys)
reps = 200
xs = np.arange(1, K + 1)
rich = np.zeros((reps, K))
for r_ in range(reps):
    perm = rng.permutation(K)
    seen = set()
    for i, idx in enumerate(perm):
        seen.update(by_study[keys[idx]])
        rich[r_, i] = len(seen)
mean = rich.mean(axis=0)
lo = np.percentile(rich, 2.5, axis=0)
hi = np.percentile(rich, 97.5, axis=0)
axc.fill_between(xs, lo, hi, color=FOCAL, alpha=0.18, lw=0)
axc.plot(xs, mean, color=FOCAL, lw=1.5)
from matplotlib.ticker import MaxNLocator
axc.xaxis.set_major_locator(MaxNLocator(integer=True))
axc.set_xlabel("study groups sampled")
axc.set_ylabel("distinct STs")
axc.set_title("c  ST richness accumulates with studies, not genomes "
              "(%d permutations)" % reps)
save(fig, "figure4")
print("rarefaction: %d studies, %d STs at full sampling"
      % (K, int(mean[-1])))
