#!/usr/bin/env python3
"""Supplementary Table S2: outcome and cause for every run in the subset test.

Reads the runner's outcome log, takes each run's LAST recorded state (rows
accumulate across passes), and joins country and sampling design from the job
list. Writes supplementary_table_S2_subset.tsv and prints the totals the
manuscript quotes, so a mismatch is visible rather than silent.
"""
import csv, pathlib, sys, collections

HERE = pathlib.Path(__file__).resolve().parent
LOG  = HERE / "logs" / "subset_outcomes.tsv"
JOBS = HERE.parent / "subset_jobs.tsv"
OUT  = HERE.parent / "05_manuscript" / "supplementary_table_S2_subset.tsv"

if not LOG.exists():
    sys.exit(f"not found: {LOG}")

state, note = {}, {}
with LOG.open() as fh:
    for row in csv.reader(fh, delimiter="\t"):
        if len(row) < 6 or not row[0] or row[0] == "run":
            continue
        state[row[0]] = row[4]          # last row wins
        note[row[0]] = row[5]

meta = {}
with JOBS.open() as fh:
    for row in csv.reader(fh, delimiter="\t"):
        if len(row) >= 6 and row[0] and row[0] != "run":
            meta[row[0]] = (row[1], row[4], row[5])   # sample, country, design

rows = []
for run in sorted(set(state) | set(meta)):
    sample, country, design = meta.get(run, ("NA", "NA", "NA"))
    st = state.get(run, "NOT_ATTEMPTED")
    assembled = "yes" if st.startswith("ASSEMBLED") else "no"
    rows.append({
        "run_accession": run, "biosample": sample, "country": country,
        "sampling_design": design, "outcome": st, "assembled": assembled,
        "cause_if_not_assembled": "" if assembled == "yes" else note.get(run, ""),
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
    w.writeheader(); w.writerows(rows)

n   = len(rows)
asm = sum(r["assembled"] == "yes" for r in rows)
print(f"wrote {OUT.name}: {n} runs, {asm} assembled ({100*asm/n:.1f}%)")

by_design = collections.defaultdict(lambda: [0, 0])
for r in rows:
    by_design[r["sampling_design"]][r["assembled"] == "no"] += 1
lost = {k: v for k, v in by_design.items() if v[1]}
print(f"{len(by_design)} sampling designs; {len(lost)} lost runs, "
      f"{len(by_design)-len(lost)} lost none")
for k, (a, b) in sorted(lost.items()):
    print(f"   {k:<24} {a}/{a+b}")
if (n, asm) != (54, 48):
    print(f"\n*** totals differ from the manuscript's 48 of 54 — check before citing ***")
