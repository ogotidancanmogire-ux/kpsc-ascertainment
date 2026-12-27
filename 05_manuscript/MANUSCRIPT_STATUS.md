# Manuscript status

*Updated 27 December 2026, 12:30 EAT.*

**Title.** How do retrieval strategy and study sampling influence
conclusions drawn from public East African *Klebsiella pneumoniae*
species complex genomes?

Ogoti Duncan Mogire · supervisor Dr Gerald Mboowa

## State

| Section | File | Words | State |
|---|---|---|---|
| Abstract | — | — | Not started. Write last. |
| Introduction | `introduction_draft.md` | ~870 | First draft |
| Methods | `methods_draft.md` | ~1,300 | First draft, two gaps |
| Results | `results_draft.md` | ~1,600 | First draft, two subsections open |
| Discussion | `discussion_draft.md` | ~2,300 | First draft, one optional subsection |
| References | `references.md` | 8 refs | Verified, 6 tool citations to add |

Analysis, table, scripts, figures, drafts and README are all consistent on
`master_table_v5.tsv` as of commit `7f78945`. No known contradiction between
any number in the prose and any number a script prints.

## Closed on 27 December 2026

- Eight references verified; the five `[CITE:]` markers in the Discussion
  filled; `references.md` created as a shared list.
- Introduction drafted. Inclusion rule stated explicitly: eight EAC member
  states plus Ethiopia, with the reason for Ethiopia given.
- **S4 advanced from 15 to 42 of 65 groups.** Every BioProject accession
  searched against Europe PMC full text; 23 groups confirmed to have no
  citing paper, which is a reproducible negative. 89 DOIs verified, one
  retracted paper identified and excluded. Ten source papers read in full.
- **Four reclassifications**, each from a methods section read in full:
  ET_referral_sepsis to `unselected`; CHAMPS_Ethiopia to
  `mortality_surveillance`; unknown_carriage to `one_health` /
  `ESBL_and_4GC_selected`; KE_XDR_ST147_case merged into
  KE_carbapenem_nonsusceptible.
- **Results 6, 9, 10 and 11 rerun.** The published figures reproduced
  exactly before any change, so before and after are comparable. Recorded in
  `results_revision.md`. Gradient 147-fold to 114-fold; Cramér's V 0.661 to
  0.637 with the aliasing stronger, not weaker; Result 11 on five uniform
  cohorts, p = 7.7e-20; study groups 65 to 64.

## Remaining, in order

1. **Tell the supervisor.** A headline figure has moved and a design
   category was corrected. He asked to be kept informed and should hear it
   before he reads a draft. The CHAMPS reclassification in particular is a
   judgement he may want a say in.
2. **Check the figures by eye.** Open `01_studies/figure3.png` and
   `figure4.png`. Panel 4a should show ET_referral_sepsis and no CHAMPS. If
   the drawn bars disagree with the captions, something read a stale table.
3. **Subset read test.** Set `PER_STRATUM = 2` in `04_reads/subset_run.sh`
   (~50 runs, ~20 GB) and run under tmux on a good connection. Overnight.
   Fills the open Results subsection and the Limitations paragraph. This is
   the only remaining item with real wall-clock cost.
4. **S4, the rest.** 26 rows marked `candidates` need a decision on which
   paper is the source; `selection_stated`, `selection_matches` and
   `date_read` are blank across all 65. Only a handful can move a number —
   the leverage analysis is in the chat and the carbapenem four are the ones
   that matter. The rest can be filled from BioProject descriptions.
5. **Methods gaps.** QC thresholds applied; definition of strategy S5.
6. **Six tool citations** for `references.md`: Pathogen Detection and the
   cited release, ENA Portal API, AMRFinderPlus and its database version,
   Kaptive, minimap2 and shovill, Clopper-Pearson.
7. **Abstract.** Write once 3 and 5 are closed.
8. **Two author enquiries.** KE_poultry_onehealth (288, University of
   Liverpool) and UG_decade_surveillance (136, Makerere University Walter
   Reed Program). Europe PMC indexes no paper citing either accession, so
   correspondence is the only route.
9. **Supervisor decision** on whether to keep the Discussion subsection
   "What this analysis got wrong". Recommendation is to keep it; it now
   covers six errors, one of them made during the 27 December revision
   itself.

## Watch items

- **Rotate the NCBI API key** exposed in earlier screenshots:
  https://account.ncbi.nlm.nih.gov/settings/ — outstanding for three weeks.
- **Do not rerun `add_metadata.py`** without checking it first. It reads and
  writes `master_table_v5.tsv`, and if it rebuilds `design` or `selection`
  from a classification file it will silently undo the four
  reclassifications. Every figure would revert without erroring.
- **Two different "undeterminable" figures are in play.** Result 8 reports
  provenance undeterminable for 805 genomes, 23%. `checklist.py` reports 5
  groups with undeterminable *selection*, 44 genomes, 1.7%. They measure
  different things. Make sure the Results text cannot be read as conflating
  them.
- **The Europe PMC search ran on 27 December 2026.** A rerun returns a
  different answer. The date is recorded in the worksheet notes.
- Ask the supervisor before any public posting about this work.
