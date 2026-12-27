"""S4: scaffold and validator for the publication-harvested retrieval.

S4 asks what corpus a careful reader would assemble by taking accessions
from the papers themselves rather than by querying an archive. It cannot
be automated: the accessions live in methods sections, data-availability
statements and supplements.

This writes two files.

  s4_worksheet.tsv   one row per study group, pre-filled with everything
                     already known, and empty columns to fill while
                     reading. This is the working sheet.

  s4_accessions.tsv  the deliverable the supervisor asked for: one row
                     per accession, linking it to its source publication
                     and study group. Starts empty with a header.

Run from 01_studies/.  Re-running never overwrites a file that exists;
pass --force to regenerate the worksheet from scratch.
"""
import os
import sys

import pandas as pd

CLASS = "study_classification_v2_final.tsv"
TABLE = "master_table_v4.tsv"
WORK = "s4_worksheet.tsv"
ACC = "s4_accessions.tsv"

# columns you fill while reading each paper
TO_FILL = [
    "publication_found",        # yes | no | unclear
    "doi",
    "pmid",
    "publication_title",
    "accessions_stated",        # yes | no | partial
    "accession_location",       # methods | data_availability | supplement | none
    "n_accessions_listed",      # integer, as the paper lists them
    "accession_type",           # bioproject | biosample | run | assembly | mixed
    "selection_stated",         # the criterion in the paper's own words
    "selection_matches",        # yes | no | partial | n/a
    "harvester",                # initials, so the record is auditable
    "date_read",
    "notes",
]

ACC_COLS = ["accession", "accession_type", "study_group", "doi", "pmid",
            "accession_location", "harvester", "date_read"]


def build():
    cls = pd.read_csv(CLASS, sep="\t", low_memory=False)
    out = (cls.groupby("study_group")
           .agg(bioprojects=("bioproject",
                             lambda s: "|".join(sorted(set(s.astype(str))))),
                design=("design", lambda s: s.mode().iat[0] if len(s) else ""),
                selection=("selection",
                           lambda s: s.mode().iat[0] if len(s) else ""),
                confidence=("confidence",
                            lambda s: s.mode().iat[0] if len(s) else ""),
                flag=("flag", lambda s: "|".join(sorted(
                    set(x for x in s.astype(str) if x and x != "nan")))),
                evidence=("evidence", lambda s: " || ".join(sorted(
                    set(x for x in s.astype(str) if x and x != "nan"))[:2])))
           .reset_index())

    try:
        m = pd.read_csv(TABLE, sep="\t", low_memory=False)
        n = m.groupby("study_group").size().rename("n_in_corpus")
        out = out.merge(n, on="study_group", how="left")
    except OSError:
        out["n_in_corpus"] = pd.NA

    for c in TO_FILL:
        out[c] = ""

    cols = (["study_group", "n_in_corpus", "bioprojects", "design",
             "selection", "confidence", "flag"] + TO_FILL + ["evidence"])
    out = out[[c for c in cols if c in out.columns]]
    out = out.sort_values("n_in_corpus", ascending=False, na_position="last")
    out.to_csv(WORK, sep="\t", index=False)
    print("wrote %s: %d study groups" % (WORK, len(out)))
    print()
    print("priority order (largest first, and the unverified ones first "
          "within that):")
    pri = out.copy()
    pri["unverified"] = ~pri.flag.astype(str).str.contains(
        "methods_verified", na=False)
    pri = pri.sort_values(["unverified", "n_in_corpus"],
                          ascending=[False, False])
    print(pri[["study_group", "n_in_corpus", "flag"]].head(12)
          .to_string(index=False))


def validate():
    w = pd.read_csv(WORK, sep="\t", low_memory=False)
    done = w.publication_found.astype(str).str.strip() != ""
    print("worksheet: %d of %d study groups filled" % (done.sum(), len(w)))
    if done.any():
        d = w[done]
        print()
        print("publication_found:")
        print(d.publication_found.value_counts().to_string())
        print()
        print("accessions_stated:")
        print(d.accessions_stated.value_counts().to_string())
        print()
        print("selection_matches the existing classification:")
        print(d.selection_matches.value_counts().to_string())
        bad = d[(d.publication_found.astype(str).str.strip() == "yes")
                & (d.doi.astype(str).str.strip() == "")
                & (d.pmid.astype(str).str.strip() == "")]
        if len(bad):
            print("\nrows claiming a publication with neither DOI nor PMID:")
            print(bad.study_group.to_string(index=False))
    try:
        a = pd.read_csv(ACC, sep="\t", low_memory=False)
        print("\n%s: %d accessions, %d study groups, %d distinct papers"
              % (ACC, len(a), a.study_group.nunique(),
                 a.doi.astype(str).nunique()))
        dup = a[a.accession.duplicated(keep=False)]
        if len(dup):
            print("duplicate accessions (%d) - check these:" % len(dup))
            print(dup.sort_values("accession").head(10).to_string(index=False))
    except OSError:
        print("\n%s not started yet" % ACC)


if __name__ == "__main__":
    force = "--force" in sys.argv
    if "--check" in sys.argv:
        validate()
    elif os.path.exists(WORK) and not force:
        print("%s already exists - not overwriting. "
              "Use --check to validate, --force to rebuild." % WORK)
        validate()
    else:
        build()
        if not os.path.exists(ACC):
            pd.DataFrame(columns=ACC_COLS).to_csv(ACC, sep="\t", index=False)
            print("\nwrote %s (empty, header only)" % ACC)
