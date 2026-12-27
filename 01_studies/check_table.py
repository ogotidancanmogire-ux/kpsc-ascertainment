"""Assert that master_table_v5.tsv still carries the 27 December 2026
reclassifications.

Each was made from a published methods section read in full. They are not
recoverable from any archive field, so if a script regenerates the table
from the archive records they vanish silently and every figure reverts to
the pre-correction numbers without erroring.

`_style.py`'s load() calls check() on every read, so any script that
touches a reverted table dies here with a named error.

Run directly to check by hand:  python3 check_table.py
"""
import sys
import pandas as pd

TABLE = "master_table_v5.tsv"

# study_group -> (column, required value, why, genomes affected)
EXPECTED = [
    ("ET_referral_sepsis", "selection", "unselected",
     "10.1128/aac.00534-22: all 301 Enterobacteriaceae from 1,416 sepsis "
     "patients were sequenced. Was ESBL_carbapenemase_selected.", 168),
    ("CHAMPS_Ethiopia", "design", "mortality_surveillance",
     "10.1016/S2666-5247(23)00290-2: post-mortem surveillance of deaths "
     "under five, not a cohort of living patients. Was sepsis_cohort.", 248),
    ("unknown_carriage", "design", "one_health",
     "10.1186/s12866-026-05232-z: human, animal, environmental and surface "
     "swabs. Was carriage_survey.", 27),
    ("unknown_carriage", "selection", "ESBL_and_4GC_selected",
     "10.1186/s12866-026-05232-z: double screen, ESBL-positive then "
     "cefepime-resistant. Was ESBL_selected.", 27),
]
EXPECTED_ROWS = 2636


def check(df=None, path=TABLE, verbose=False):
    """Raise RuntimeError if any reclassification is missing."""
    if df is None:
        df = pd.read_csv(path, sep="\t", dtype=str, low_memory=False)

    problems = []
    if len(df) != EXPECTED_ROWS:
        problems.append("row count is %d, expected %d" % (len(df), EXPECTED_ROWS))

    for group, column, value, why, n in EXPECTED:
        rows = df[df.study_group == group]
        if rows.empty:
            problems.append("study group %r is absent" % group)
            continue
        got = sorted(set(rows[column].fillna("<missing>")))
        if got != [value]:
            problems.append(
                "%s.%s is %s, expected %r (%d genomes)\n      %s"
                % (group, column, got, value, n, why))

    if problems:
        raise RuntimeError(
            "\n\n  master_table_v5.tsv has lost the 27 Dec 2026 "
            "reclassifications.\n  Do not use it; the figures would revert "
            "to the pre-correction numbers.\n\n  "
            + "\n  ".join(problems)
            + "\n\n  Most likely cause: add_metadata.py rebuilt design or "
              "selection from the\n  archive records. Restore with:  "
              "git checkout -- 01_studies/master_table_v5.tsv\n")

    if verbose:
        print("check_table: %d rows, all %d reclassifications present"
              % (len(df), len(EXPECTED)))
    return True


if __name__ == "__main__":
    try:
        check(verbose=True)
    except (RuntimeError, FileNotFoundError) as e:
        print("FAIL:", e, file=sys.stderr)
        sys.exit(1)
    sys.exit(0)
