"""Figure 6 - What a species-name filter discards.

ENA holds East African Klebsiella records whose submitted species name
falls outside the KpSC. This figure shows where those records go once the
genome is consulted, and which of the two archives catches the error.
Run from 01_studies/.
"""
import re
from _style import *

NC = "../ncbi_check"
GCA = re.compile(r"(GC[AF]_\d+)")


def acc_of(strain):
    """Base accession, version stripped: ENA omits it, Kleborate keeps it."""
    m = GCA.search(str(strain))
    return m.group(1) if m else None


# ---- inputs ----------------------------------------------------------
s6 = pd.read_csv("%s/s6_noncomplex_accessions.tsv" % NC, sep="\t")
s6["biosample"] = s6.biosample.astype(str)
ALL = set(s6.biosample)

amap = pd.read_csv("%s/s6_assembly_map.tsv" % NC, sep="\t")
amap = amap[amap.accession.astype(str).str.match(r"GC[AF]_")]
acc2bs = dict(zip(amap.accession.astype(str).str.split(".").str[0],
                  amap.biosample.astype(str)))

mt = load("master_table_v5.tsv")
prev = mt[mt.biosample.astype(str).isin(ALL)]
B_prev = dict(zip(prev.biosample.astype(str), prev.sp_kleborate.astype(str)))

kl = pd.read_csv("%s/s6_kleborate.txt" % NC, sep="\t")
SP = [c for c in kl.columns if c.endswith("species__species")][0]
B_new = {}
for _, r in kl.iterrows():
    a = acc_of(r["strain"])
    if a and a in acc2bs:
        B_new[acc2bs[a]] = str(r[SP])

try:
    up = pd.read_csv("%s/s6_unplaced.tsv" % NC, sep="\t")
    UNPL = {acc2bs[a] for a in map(acc_of, up["strain"])
            if a and a in acc2bs}
except OSError:
    UNPL = set()

KPSC = ["pneumoniae", "variicola", "quasipneumoniae",
        "quasivariicola", "africana"]
in_kpsc = lambda n: any(k in str(n).lower() for k in KPSC)

# ---- buckets ---------------------------------------------------------
kpsc_ncbi = {b for b, v in B_prev.items() if in_kpsc(v)}
kpsc_here = {b for b, v in B_new.items() if in_kpsc(v)} - kpsc_ncbi
outside = {b for b, v in B_new.items() if not in_kpsc(v)} - kpsc_ncbi
unpl = UNPL - kpsc_ncbi - kpsc_here - outside
uncheck = ALL - kpsc_ncbi - kpsc_here - outside - unpl

buckets = [
    ("Confirmed KpSC,\ncaught by NCBI ANI", len(kpsc_ncbi), FOCAL),
    ("Confirmed KpSC,\nfound by genotyping here", len(kpsc_here), OI[0]),
    ("Confirmed outside\nthe complex", len(outside), OTHER),
    ("Genotyped, species\nnot assignable", len(unpl), OI[1]),
    ("No assembly,\nuncheckable by anyone", len(uncheck), OI[5]),
]
tot = sum(b[1] for b in buckets)
print("bucket totals (should sum to %d):" % len(ALL))
for lab, n, _ in buckets:
    print("  %-42s %3d" % (lab.replace("\n", " "), n))
print("  %-42s %3d" % ("SUM", tot))

# ---- figure ----------------------------------------------------------
fig = plt.figure(figsize=(7.2, 4.2))
gs = fig.add_gridspec(2, 1, height_ratios=[0.5, 1.15], hspace=0.95)

# (a) where the records go
axa = fig.add_subplot(gs[0])
left = 0.0
for lab, n, c in buckets:
    if n == 0:
        continue
    axa.barh([0], [n], left=left, color=c, height=0.5, zorder=2)
    if n >= 20:
        axa.text(left + n / 2.0, 0, str(n), ha="center", va="center",
                 color="white", fontsize=8, fontweight="bold")
    left += n
axa.set_xlim(0, tot)
axa.set_ylim(-0.38, 0.38)
axa.set_yticks([])
axa.set_xlabel("ENA records named outside the KpSC")
for sp in ("left",):
    axa.spines[sp].set_visible(False)
h = [plt.Rectangle((0, 0), 1, 1, color=c) for _, n, c in buckets if n]
l = [lab.replace("\n", " ") for lab, n, _ in buckets if n]
axa.legend(h, l, frameon=False, fontsize=6.5, ncol=3,
           loc="upper left", bbox_to_anchor=(0, 2.05),
           handlelength=1.0, handletextpad=0.4, columnspacing=1.0)
kp = len(kpsc_ncbi) + len(kpsc_here)
axa.set_title("a  %d of %d are genuine complex members; "
              "an ENA name filter drops all of them"
              % (kp, tot), pad=14)

# (b) by submitted name
axb = fig.add_subplot(gs[1])
ena = pd.concat([pd.read_csv(f, sep="\t", dtype=str)
                 for f in __import__("glob").glob("../reads_*.tsv")],
                ignore_index=True).drop_duplicates("sample_accession")
arch = dict(zip(ena.sample_accession.astype(str), ena.scientific_name))
rows = []
for b in ALL:
    if b in kpsc_ncbi or b in kpsc_here:
        st = "confirmed KpSC"
    elif b in outside:
        st = "confirmed outside"
    elif b in unpl:
        st = "not assignable"
    else:
        st = "uncheckable"
    rows.append({"name": str(arch.get(b, "unknown")), "state": st})
t = pd.DataFrame(rows)
t["name"] = t.name.str.replace("Klebsiella ", "K. ", regex=False)
keep = t.name.value_counts()
keep = keep[keep >= 3].index
t = t[t.name.isin(keep)]
order = ["confirmed KpSC", "confirmed outside", "not assignable",
         "uncheckable"]
cmap = {"confirmed KpSC": FOCAL, "confirmed outside": OTHER,
        "not assignable": OI[1], "uncheckable": OI[5]}
ct = pd.crosstab(t.name, t.state).reindex(columns=order, fill_value=0)
ct = ct.loc[ct.sum(axis=1).sort_values().index]
y = np.arange(len(ct))
left = np.zeros(len(ct))
for st in order:
    axb.barh(y, ct[st].values, left=left, color=cmap[st], height=0.68,
             zorder=2)
    left += ct[st].values
axb.set_yticks(y)
axb.set_yticklabels(["%s (n=%d)" % (i, s)
                     for i, s in zip(ct.index, ct.sum(axis=1))])
axb.set_xlabel("records")
axb.set_title("b  Submitted name against what the genome says "
              "(names with n $\\geq$ 3)")
save(fig, "figure6")
