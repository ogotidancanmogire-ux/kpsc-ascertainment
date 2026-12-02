"""Reporting checklist - one row per study group.

Produces reporting_checklist.tsv and reporting_checklist.md: what the
public record discloses about each contributing study, and what it does
not. This is the artefact a reader uses to judge whether any pooled
estimate from these data means anything.
Run from 01_studies/.
"""
from _style import *

CLASS = "study_classification_v2_final.tsv"
BAD = {"", "not collected", "missing", "not applicable", "na",
       "unknown", "none", "-", "nan"}

m = load()
try:
    cls = pd.read_csv(CLASS, sep="\t", low_memory=False)
except OSError:
    cls = None
    print("note: %s not found; confidence/flag columns omitted" % CLASS)


def pct_filled(d, c):
    if c not in d.columns:
        return np.nan
    raw = d[c]
    v = raw.astype("object").where(raw.notna(), "nan").astype(str).str.strip().str.lower()
    return round(100.0 * (~v.isin(BAD)).mean(), 1)


rows = []
for g, d in m.groupby("study_group"):
    sel = d.selection.fillna("unclear")
    des = d.design.fillna("unknown")
    row = {
        "study_group": g,
        "n_genomes": len(d),
        "n_bioprojects": d.bioproject_asm.nunique()
            if "bioproject_asm" in d.columns else np.nan,
        "countries": "|".join(sorted(
            set(d.country.dropna().astype(str)))) or "unknown",
        "design": des.mode().iat[0] if len(des) else "unknown",
        "selection": sel.mode().iat[0] if len(sel) else "unclear",
        "design_pure": round(100.0 * des.value_counts(
            normalize=True).iat[0], 1),
        "selection_pure": round(100.0 * sel.value_counts(
            normalize=True).iat[0], 1),
        "date_pct": pct_filled(d, "collection_date"),
        "source_pct": pct_filled(d, "isolation_source"),
        "host_pct": pct_filled(d, "host"),
        "esbl_pct": round(100.0 * d.esbl.fillna(0).astype(float).mean(), 1)
            if "esbl" in d.columns else np.nan,
        "carb_pct": round(100.0 * d.carb.fillna(0).astype(float).mean(), 1)
            if "carb" in d.columns else np.nan,
    }
    rows.append(row)

out = pd.DataFrame(rows).sort_values("n_genomes", ascending=False)

if cls is not None and "study_group" in cls.columns:
    keep = [c for c in ["study_group", "confidence", "flag"]
            if c in cls.columns]
    agg = (cls[keep].drop_duplicates("study_group")
           if len(keep) > 1 else None)
    if agg is not None:
        out = out.merge(agg, on="study_group", how="left")

out.to_csv("reporting_checklist.tsv", sep="\t", index=False)

with open("reporting_checklist.md", "w") as fh:
    fh.write("# Reporting checklist: East African KpSC study groups\n\n")
    fh.write("%d study groups, %d genomes. `*_pure` is the share of a "
             "group's genomes falling in its modal category; `*_pct` is "
             "metadata completeness.\n\n"
             % (len(out), int(out.n_genomes.sum())))
    fh.write(out.to_markdown(index=False))
    fh.write("\n")

print(out.head(20).to_string(index=False))
print("\n%d study groups written to reporting_checklist.tsv / .md"
      % len(out))
unclear = out[out.selection == "unclear"]
print("groups with undeterminable selection: %d (%d genomes, %.1f%%)"
      % (len(unclear), unclear.n_genomes.sum(),
         100.0 * unclear.n_genomes.sum() / out.n_genomes.sum()))
