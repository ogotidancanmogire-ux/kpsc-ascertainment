#!/usr/bin/env python3
"""Build Supplementary Table S1: per-study-group classification and evidence.

WHY THIS EXISTS
---------------
The basis of classification must be defined in exactly one place. It was
previously derived twice - once into the Results prose and once into the
worksheet's `flag` column - and the two drifted apart: the worksheet yielded
14 groups / 1,545 genomes read in full while the Results published 12 / 1,372.
Deriving it here, and recomputing the Results numbers from this script's
output, makes the supplement and the manuscript agree by construction.

If you change READ_IN_FULL or NO_SOURCE below, rerun this and update the
corresponding sentence in results_draft.md with the printed counts.

    python3 make_supplementary.py
        -> supplementary_table_S1_classification.tsv
"""
import pandas as pd
import sys

WORKSHEET = "s4_worksheet.tsv"
MASTER    = "master_table_v5.tsv"
OUT       = "supplementary_table_S1_classification.tsv"

# One publication depositing to two accessions is one study group.
MERGE = {"KE_XDR_ST147_case": "KE_carbapenem_nonsusceptible"}   # 10.1371/journal.pone.0246937

# Source publication obtained and its methods read in full.
READ_IN_FULL = [
    "ARCH_CDC", "CHAMPS_Ethiopia", "KE_neonatal_invasive", "global_convergence",
    "MBIRA", "KE_newborn_transmission", "TZ_BSI", "unknown_carriage", "NeoOBS",
    "FQ_ESBL_children", "KE_WesternKenya_CK", "KE_carbapenem_nonsusceptible",
    "BARNARDS", "TZ_ESBL_carriage_UTI",
    # added 27 Dec 2026 - the worksheet `flag` column was never updated after
    # these three were resolved by reading. Confirm against your own records.
    "ET_referral_sepsis",   # 10.1128/aac.00534-22   -> drove a reclassification
    "TZ_SeqAfrica_RRH",     # 10.3389/fpubh.2025.1716498
    "KE_MDR_clinical",      # 10.3201/eid3014.240370
]

# No publication citing the queried accessions was identified using the
# documented search strategy, and neither archive publishes a contact.
NO_SOURCE = ["KE_poultry_onehealth", "KE_NairobiRiver_CRE", "TZ_NDM5",
             "UG_carbapenem_resistant"]

INFERRED = "inferred from BioProject description"
READ     = "methods read in full"
NONE     = "no source identified"


def main():
    w = pd.read_csv(WORKSHEET, sep="\t", dtype=str).fillna("")
    w["n"] = pd.to_numeric(w.n_in_corpus, errors="coerce").fillna(0).astype(int)
    m = pd.read_csv(MASTER, sep="\t", dtype=str, low_memory=False)

    w["study_group"] = w.study_group.replace(MERGE)
    join = lambda s: " | ".join(sorted({x for x in s if x}))
    agg = {c: join for c in w.columns if c not in ("study_group", "n")}
    agg["n"] = "sum"
    w = w.groupby("study_group", as_index=False).agg(agg)

    w["basis"] = INFERRED
    w.loc[w.study_group.isin(READ_IN_FULL), "basis"] = READ
    w.loc[w.study_group.isin(NO_SOURCE),    "basis"] = NONE

    ctry = (m.groupby("study_group")["country"]
              .agg(lambda s: ", ".join(sorted(set(s.dropna())))).to_dict())
    w["countries"] = w.study_group.map(ctry).fillna("read-only, no assembly")

    out = pd.DataFrame({
        "study_group": w.study_group,
        "countries": w.countries,
        "genomes_in_assembly_corpus": w.n,
        "bioprojects": w.bioprojects,
        "sampling_design": w.design,
        "isolate_selection": w.selection,
        "classification_confidence": w.confidence,
        "basis_of_classification": w.basis,
        "source_publication_doi": w.doi,
        "selection_criterion_as_stated_in_source": w.selection_stated,
        "archive_record_matches_published_methods": w.selection_matches,
        "evidence": w.evidence,
        "notes": w.notes,
        "recorded_by": w.harvester,
    }).sort_values(["basis_of_classification", "genomes_in_assembly_corpus"],
                   ascending=[True, False])
    out.to_csv(OUT, sep="\t", index=False)

    tot_g, tot_n = len(out), int(out.genomes_in_assembly_corpus.sum())
    if tot_n != 2636:
        sys.exit(f"genome total is {tot_n}, expected 2636 - check the merge")
    print(f"wrote {OUT}: {tot_g} study groups, {tot_n} genomes\n")
    print("Paste these into results_draft.md:")
    for b, g in out.groupby("basis_of_classification"):
        n = int(g.genomes_in_assembly_corpus.sum())
        print(f"  {b:<38} {len(g):>3} groups  {n:>5} genomes  ({100*n/tot_n:.1f}%)")


if __name__ == "__main__":
    main()
