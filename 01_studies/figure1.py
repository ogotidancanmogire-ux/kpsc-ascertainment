"""Figure 1 - What the public East African KpSC corpus is made of.

Four panels: country composition, study-design composition, temporal
coverage, and metadata completeness. Run from 01_studies/.
"""
from _style import *

m = load()
ST = col(m, "mlst__ST", required=False)

fig = plt.figure(figsize=(7.2, 5.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1],
                      hspace=0.45, wspace=0.42)

# ---- a. genomes and studies by country -------------------------------
axa = fig.add_subplot(gs[0, 0])
cc = (m.groupby(m.country.fillna("unknown"))
        .agg(genomes=("study_group", "size"),
             studies=("study_group", "nunique"))
        .sort_values("genomes"))
y = np.arange(len(cc))
axa.barh(y, cc.genomes, color=FOCAL, height=0.72, zorder=2)
axa.set_yticks(y)
axa.set_yticklabels(cc.index)
axa.set_xlabel("genomes")
for i, (g, s) in enumerate(zip(cc.genomes, cc.studies)):
    axa.text(g + max(cc.genomes) * 0.015, i, "%d st" % s,
             va="center", fontsize=6, color=META)
axa.set_xlim(0, cc.genomes.max() * 1.22)
axa.set_title("a  Genomes per country, with contributing studies")

# ---- b. genomes by study design --------------------------------------
axb = fig.add_subplot(gs[0, 1])
dd = (m.groupby(m.design.fillna("unknown"))
        .agg(genomes=("study_group", "size"),
             studies=("study_group", "nunique"))
        .sort_values("genomes"))
dd = dd[dd.genomes >= 5]
y = np.arange(len(dd))
axb.barh(y, dd.genomes, color=OTHER, height=0.72, zorder=2)
axb.set_yticks(y)
axb.set_yticklabels([s.replace("_", " ") for s in dd.index])
axb.set_xlabel("genomes")
axb.set_title("b  Genomes per study design (n $\\geq$ 5)")

# ---- c. temporal coverage --------------------------------------------
axc = fig.add_subplot(gs[1, 0])
yr = pd.to_numeric(m.collection_date.astype(str).str.extract(
    r"(\d{4})")[0], errors="coerce")
yr = yr[(yr >= 1990) & (yr <= 2026)]
vc = yr.value_counts().sort_index()
axc.bar(vc.index, vc.values, color=FOCAL, width=0.8, zorder=2)
axc.set_xlabel("collection year")
axc.set_ylabel("genomes")
miss = 100.0 * (1 - len(yr) / float(len(m)))
axc.set_title("c  Collection year (%.1f%% undated)" % miss)

# ---- d. metadata completeness ----------------------------------------
axd = fig.add_subplot(gs[1, 1])
BAD = {"", "not collected", "missing", "not applicable", "na",
       "unknown", "none", "-", "nan"}


def filled(s):
    raw = m[s]
    v = raw.astype("object").where(raw.notna(), "nan").astype(str).str.strip().str.lower()
    return 100.0 * (~v.isin(BAD)).mean()


fields = ["country", "collection_date", "isolation_source", "host"]
fields = [f for f in fields if f in m.columns]
vals = [filled(f) for f in fields]
y = np.arange(len(fields))
axd.barh(y, vals, color=OTHER, height=0.6, zorder=2)
axd.set_yticks(y)
axd.set_yticklabels([f.replace("_", " ") for f in fields])
axd.set_xlim(0, 100)
axd.set_xlabel("% of genomes with a usable value")
for i, v in enumerate(vals):
    axd.text(v + 1.5, i, "%.1f" % v, va="center", fontsize=7, color=META)
axd.set_title("d  Metadata completeness")

n_studies = m.study_group.nunique()
fig.suptitle("")
save(fig, "figure1")
print("genomes=%d  study groups=%d  countries=%d"
      % (len(m), n_studies, m.country.nunique()))
if ST:
    print("distinct STs=%d" % m[ST].nunique())
