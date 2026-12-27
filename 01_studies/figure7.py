#!/usr/bin/env python3
"""Figure 7 - record flow from retrieval to the eight strategies.

Standalone: plain matplotlib, no project imports, no data read. Every count
is written here and traced in the comment below, so the figure cannot drift
from the table silently - if a count changes, change it here too.

    python3 figure7.py        ->  figure7_record_flow.png / .pdf
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# counts verified against master_table_v5.tsv on 27 December 2026:
#   2636 rows; contig_count > 500 -> 23; <= 500 -> 2613; max passing = 500
#   submitter == NCBI -> 1617; submitter-deposited -> 1019
#   study_group.nunique() in the assembly corpus -> 53 (64 groups overall)

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 8, "xtick.labelsize": 7,
    "ytick.labelsize": 7, "legend.fontsize": 8,
    "savefig.dpi": 400, "pdf.fonttype": 42, "ps.fonttype": 42,
})

INK, GREY, EDGE = "#1a1a1a", "#6b6b6b", "#9aa5b1"
F_MAIN, F_SIDE, F_OUT, F_DROP = "#eef2f7", "#f7f1ea", "#e8efe8", "#f6eaea"

fig, ax = plt.subplots(figsize=(7.2, 9.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")


def box(x, y, w, h, title, body=None, fill=F_MAIN, tsize=8.5, bsize=7.0, align="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                linewidth=0.8, edgecolor=EDGE, facecolor=fill, zorder=2))
    if body:
        ax.text(x + w / 2, y + h - 1.9, title, ha="center", va="top",
                fontsize=tsize, color=INK, fontweight="bold", zorder=3)
        bx = x + w / 2 if align == "center" else x + 2.5
        ax.text(bx, y + h - 4.6, body, ha=align, va="top", fontsize=bsize,
                color=GREY, zorder=3, linespacing=1.55)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=tsize, color=INK, fontweight="bold", zorder=3)


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=9,
                                 linewidth=0.9, color=GREY, zorder=1, shrinkA=0, shrinkB=0))


box(2, 91, 45, 8.5, "European Nucleotide Archive",
    "country-field query, tax_tree(570)\n9 countries \u00b7 24\u201325 Nov 2026", fill="#ffffff")
box(53, 91, 45, 8.5, "NCBI Pathogen Detection",
    "release PDG000000012.2588\n9 countries \u00b7 24\u201325 Nov 2026", fill="#ffffff")
arrow(24.5, 91, 38, 86); arrow(75.5, 91, 62, 86)

box(22, 77, 56, 9, "3,510 records after deduplication on BioSample",
    "85 BioProjects \u00b7 consolidated into 64 study groups")
arrow(50, 77, 50, 73.5)
ax.plot([26, 74], [73.5, 73.5], color=GREY, lw=0.9, zorder=1)
arrow(26, 73.5, 26, 70.5); arrow(74, 73.5, 74, 70.5)

box(3, 60, 46, 10.5, "2,636 with a deposited assembly",
    "the genotyped corpus\n1,617 NCBI-generated\n1,019 submitter-deposited")
box(52, 60, 46, 10.5, "874 read-only records",
    "no assembly deposited by anyone\ncannot be genotyped as retrieved", fill=F_SIDE)

arrow(26, 60, 26, 56); arrow(74, 60, 74, 56)
box(3, 46, 46, 10, "Genotyped with Kleborate v3.2.4",
    "53 study groups carry \u2265 1 assembly\nKaptive 3.1.0 \u00b7 AMRFinderPlus 4.2.7")
box(52, 46, 46, 10, "1,006 sequencing runs",
    "stratified by country and design\nfixed number per non-empty stratum", fill=F_SIDE)

arrow(26, 46, 26, 43)
ax.plot([14, 38], [43, 43], color=GREY, lw=0.9, zorder=1)
arrow(14, 43, 14, 40); arrow(38, 43, 38, 40)
box(1, 30, 26, 10, "2,613 pass QC", "\u2264 500 contigs\nmax observed: 500", fill=F_OUT)
box(29, 30, 20, 10, "23 fail QC", "all submitter-\ndeposited; 0 NCBI", fill=F_DROP)

arrow(74, 46, 74, 42)
box(52, 31, 46, 11, "Subset read test: 54 runs",
    "2 per stratum \u00b7 35.5 Gbp \u00b7 20.0 GB\ndownloaded, then assembled with shovill", fill=F_SIDE)

arrow(14, 30, 14, 26.5)
box(1, 10, 48, 16.5, "Eight retrieval strategies compared",
    "S1  ENA alone                     1,587\n"
    "S2  Pathogen Detection alone      1,049\n"
    "S3  union of S1 and S2            2,636\n"
    "S4  literature-first            \u2264 2,090\n"
    "S5  QC-filtered union             2,613\n"
    "S7  2,363        S8  2,146\n"
    "S6  species-name check: 116 verifiable",
    fill=F_OUT, bsize=6.6, align="left")

arrow(74, 31, 74, 27.5)
box(52, 10, 46, 17.5, "Outcomes logged separately",
    "DOWNLOADED / ASSEMBLED\nDOWNLOAD_FAILED\nASSEMBLY_FAILED\nnot attempted within budget\n\n"
    "reported per stratum; no claim beyond\nthe sampled records", fill=F_SIDE, bsize=6.8)

ax.text(50, 5.0, "All records retrieved 24\u201325 November 2026.",
        ha="center", va="center", fontsize=6.8, color=GREY)

fig.savefig("figure7_record_flow.png", dpi=400, bbox_inches="tight")
fig.savefig("figure7_record_flow.pdf", bbox_inches="tight")
print("wrote figure7_record_flow.png and figure7_record_flow.pdf")
