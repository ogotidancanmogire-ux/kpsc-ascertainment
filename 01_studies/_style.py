"""Shared figure style for the KpSC ascertainment paper.
Matches figure2.py. Import with:  from _style import *
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import beta
from check_table import check

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "axes.titleweight": "regular",
    "savefig.dpi": 400, "savefig.bbox": "tight",
    "pdf.fonttype": 42, "ps.fonttype": 42})

FOCAL, OTHER, META = "#1f4e79", "#9aa0a6", "#5f6368"
OI = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9",
      "#D55E00", "#444444", "#8C6D31", "#7570B3"]

TABLE = "master_table_v5.tsv"


def load(path=TABLE):
    m = pd.read_csv(path, sep="\t", low_memory=False)
    check(m)
    return m


def col(m, needle, required=True):
    """Find a column whose name contains `needle` (case-insensitive)."""
    hits = [c for c in m.columns if needle.lower() in c.lower()]
    if not hits:
        if required:
            raise KeyError("no column containing %r" % needle)
        return None
    hits.sort(key=len)
    return hits[0]


def ci(k, n):
    """Clopper-Pearson 95% interval, returned as percentages."""
    if n == 0:
        return 0.0, 0.0
    lo = beta.ppf(0.025, k, n - k + 1) if k else 0.0
    hi = beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return 100.0 * lo, 100.0 * hi


def rate_table(m, group, outcome, min_n=1):
    """Per-group count, percentage and exact CI for a 0/1 outcome."""
    rows = []
    for g, d in m.groupby(group):
        n = len(d)
        if n < min_n:
            continue
        k = int(d[outcome].fillna(0).astype(float).sum())
        lo, hi = ci(k, n)
        rows.append({group: str(g), "n": n, "k": k,
                     "pct": 100.0 * k / n, "lo": lo, "hi": hi,
                     "studies": d.study_group.nunique()})
    cols = [group, "n", "k", "pct", "lo", "hi", "studies"]
    if not rows:
        return pd.DataFrame(columns=cols)
    return pd.DataFrame(rows)[cols].sort_values("pct")


def panel_letter(ax, letter, dx=-0.18, dy=1.02):
    ax.text(dx, dy, letter, transform=ax.transAxes,
            fontsize=10, fontweight="bold", va="bottom", ha="left")


def forest(ax, labels, pct, lo, hi, colors=None, xlabel=""):
    y = np.arange(len(labels))
    colors = colors if colors is not None else [FOCAL] * len(labels)
    for i, (p, a, b, c) in enumerate(zip(pct, lo, hi, colors)):
        ax.plot([a, b], [i, i], color=c, lw=1.4, solid_capstyle="round",
                zorder=2)
        ax.plot([p], [i], "o", ms=5, color=c, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlabel(xlabel)
    ax.set_ylim(-0.7, len(labels) - 0.3)
    return ax


def save(fig, name):
    fig.savefig(name + ".png")
    fig.savefig(name + ".pdf")
    print("wrote %s.png and %s.pdf" % (name, name))
