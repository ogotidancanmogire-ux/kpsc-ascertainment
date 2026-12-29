#!/usr/bin/env python3
"""Figure 8: read-level attrition by sampling design.

Reads the runner's outcome log, takes each run's LAST state, and splits the
non-assembled runs by the cause recorded in the note column. Plain matplotlib,
no external style dependency, so it runs anywhere the rest of the repo does.
"""
import csv, pathlib, sys, collections
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
LOG, JOBS = HERE / "logs" / "subset_outcomes.tsv", HERE.parent / "subset_jobs.tsv"
OUT = HERE.parent / "01_studies" / "figure8_subset_attrition.png"   # beside the other figures
if not LOG.exists():
    sys.exit(f"not found: {LOG}")

def classify(note):
    n = (note or "").lower()
    if "long-read" in n or "long read" in n:  return "long-read deposit"
    if "coverage" in n or "fold" in n:        return "coverage too low"
    return "transfer incomplete"

state, note = {}, {}
for row in csv.reader(LOG.open(), delimiter="\t"):
    if len(row) >= 6 and row[0] and row[0] != "run":
        state[row[0]], note[row[0]] = row[4], row[5]
design = {r[0]: r[5] for r in csv.reader(JOBS.open(), delimiter="\t")
          if len(r) >= 6 and r[0] and r[0] != "run"}

CAUSES = ["long-read deposit", "coverage too low", "transfer incomplete"]
D = collections.defaultdict(lambda: dict({"assembled": 0}, **{c: 0 for c in CAUSES}))
for run, st in state.items():
    d = design.get(run, "unclassified").replace("_", " ").replace("unknown", "unclassified")
    D[d]["assembled" if st.startswith("ASSEMBLED") else classify(note.get(run))] += 1

order = sorted(D, key=lambda k: (D[k]["assembled"] / sum(D[k].values()),
                                 -sum(D[k].values())), reverse=True)[::-1]
y = np.arange(len(order))

plt.rcParams.update({"font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "legend.fontsize": 8,
                     "savefig.dpi": 400, "savefig.bbox": "tight",
                     "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(7.2, 4.0), layout="constrained")
col = {"long-read deposit": "#C0392B", "coverage too low": "#E08A2E",
       "transfer incomplete": "#6B6B6B"}
hat = {"long-read deposit": None, "coverage too low": "//", "transfer incomplete": "xx"}

ax.barh(y, [D[k]["assembled"] for k in order], color="#B8B8B8",
        edgecolor="white", linewidth=0.6, label="assembled", height=0.68)
left = np.array([D[k]["assembled"] for k in order], dtype=float)
for c in CAUSES:
    w = np.array([D[k][c] for k in order], dtype=float)
    if w.sum() == 0:
        continue
    ax.barh(y, w, left=left, color=col[c], edgecolor="white", linewidth=0.6,
            hatch=hat[c], label=c, height=0.68)
    left += w
for yi, k in zip(y, order):
    n = sum(D[k].values())
    ax.text(n + 0.18, yi, f"{D[k]['assembled']}/{n}", va="center", ha="left",
            fontsize=7, color="#4A4A4A")

ax.set_yticks(y); ax.set_yticklabels(order)
ax.set_xlabel("runs retrieved at read level")
ax.set_xlim(0, max(sum(D[k].values()) for k in order) + 1.6)
fig.legend(loc="outside lower center", ncols=4, frameon=False)
fig.savefig(OUT)
tot = sum(sum(D[k].values()) for k in order)
asm = sum(D[k]["assembled"] for k in order)
print(f"wrote {OUT.name}: {asm} of {tot} assembled across {len(order)} designs")
