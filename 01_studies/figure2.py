import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import beta

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "xtick.direction": "out", "ytick.direction": "out",
    "axes.titlelocation": "left", "axes.titleweight": "regular",
    "figure.dpi": 150, "savefig.dpi": 400, "savefig.bbox": "tight",
    "pdf.fonttype": 42, "ps.fonttype": 42,
})
FOCAL, OTHER, META = "#1f4e79", "#9aa0a6", "#5f6368"

m = pd.read_csv("master_table_v5.tsv", sep="\t", dtype=str, low_memory=False)
for c in ["esbl","carb","ybt","iuc"]:
    m[c] = m[c].astype(str).str.lower().isin(["true","1"])
P = "klebsiella_pneumo_complex__"
m["ST"] = m[P+"mlst__ST"]

BAD = ["","not collected","missing","not applicable","NA","unknown","none","-"]
ok = lambda c: ~m[c].fillna("").str.strip().isin(BAD)
complete = ok("collection_date") & ok("isolation_source") & ok("host")

S = {"S1": m["src"]=="ENA", "S2": m["src"]!="ENA",
     "S3": pd.Series(True, index=m.index),
     "S7": m["sp_kleborate"]=="Klebsiella pneumoniae", "S8": complete}
SLAB = {"S1":"S1\nENA\nonly","S2":"S2\nPD\nonly","S3":"S3\nunion",
        "S7":"S7\nK. pneumoniae\nonly","S8":"S8\ncomplete\nmetadata"}
EST = [("esbl","ESBL carriage"),("carb","Carbapenemase"),
       ("ybt","Yersiniabactin"),("iuc","Aerobactin")]

def ci(k,n):
    lo = 0.0 if k==0 else beta.ppf(0.025,k,n-k+1)
    hi = 1.0 if k==n else beta.ppf(0.975,k+1,n-k)
    return 100*lo, 100*hi

fig = plt.figure(figsize=(7.2, 5.2))
gs = fig.add_gridspec(2, 4, height_ratios=[1, 1.15], hspace=0.28, wspace=0.45)

for j, (col, title) in enumerate(EST):
    ax = fig.add_subplot(gs[0, j])
    for i, (k, mask) in enumerate(S.items()):
        s = m[mask]
        p = 100*s[col].mean()
        lo, hi = ci(int(s[col].sum()), len(s))
        c = FOCAL if k == "S1" else OTHER
        ax.plot([i, i], [lo, hi], color=c, lw=1.1, zorder=2)
        ax.plot(i, p, "o", ms=4.5, color=c, zorder=3)
    ax.set_xticks(range(len(S)))
    ax.set_xticklabels(list(S.keys()))
    ax.set_title(title)
    ax.margins(x=0.18, y=0.18)
    if j == 0:
        ax.set_ylabel("Genomes carrying (%)")
fig.text(0.5, 0.955, "Retrieval strategy changes what the archives appear to show",
         ha="center", fontsize=9)
fig.text(0.013, 0.945, "a", fontweight="bold", fontsize=10)

axb = fig.add_subplot(gs[1, :])
ranks = {k: list(m[mask]["ST"].value_counts().head(5).index)
         for k, mask in S.items()}
allst = sorted({s for v in ranks.values() for s in v})
OI = ["#0072B2","#E69F00","#009E73","#CC79A7","#56B4E9",
      "#D55E00","#444444","#8C6D31","#7570B3"]
col = {s: OI[i % len(OI)] for i, s in enumerate(allst)}
xs = range(len(S))
for st in allst:
    pos = {i: ranks[k].index(st)+1 for i, k in enumerate(S) if st in ranks[k]}
    for i in sorted(pos):
        if i+1 in pos:
            axb.plot([i, i+1], [pos[i], pos[i+1]],
                     color=col[st], lw=1.3, alpha=0.85, zorder=2)
    for x, y in pos.items():
        axb.plot(x, y, "o", ms=5, color=col[st], zorder=3)
for i, k in enumerate(S):
    for r, st in enumerate(ranks[k], start=1):
        axb.annotate(st, (i, r), xytext=(0, 9), textcoords="offset points",
                     ha="center", fontsize=7, color=col[st])
axb.set_xticks(list(xs)); axb.set_xticklabels([SLAB[k] for k in S])
axb.set_yticks(range(1, 6)); axb.set_ylim(5.6, 0.3)
axb.set_ylabel("Rank by frequency")
axb.set_title("Top-five lineage ranking, by strategy")
axb.margins(x=0.06)
fig.text(0.013, 0.47, "b", fontweight="bold", fontsize=10)

axb.annotate("a gap means the lineage left the top five under that strategy",
             xy=(0.5, -0.30), xycoords="axes fraction", ha="center",
             fontsize=7, color=META)
fig.savefig("figure2.png")
print("saved figure2.png")
import PIL.Image as I
im = I.open("figure2.png")
print("size:", im.size, " width in:", round(im.size[0]/400, 2), "in at 400 dpi")
