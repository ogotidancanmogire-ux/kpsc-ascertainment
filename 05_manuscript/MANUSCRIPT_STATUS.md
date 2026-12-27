# Manuscript status

*Updated 27 December 2026, 13:25 EAT. End of day.*

**Title.** How do retrieval strategy and study sampling influence
conclusions drawn from public East African *Klebsiella pneumoniae*
species complex genomes?

Ogoti Duncan Mogire · supervisor Dr Gerald Mboowa

## The manuscript is drafted end to end

| Section | File | Words | State |
|---|---|---|---|
| Abstract | `abstract_draft.md` | 293 | Draft, one gap (subset result) |
| Introduction | `introduction_draft.md` | ~870 | Draft |
| Methods | `methods_draft.md` | ~1,400 | Draft, no known gaps |
| Results | `results_draft.md` | ~1,600 | Draft, two subsections open |
| Discussion | `discussion_draft.md` | ~2,300 | Draft, one optional subsection |
| References | `kpsc_references.bib` | 18 entries | Every DOI verified |

Table, scripts, figures, drafts and README are consistent on
`master_table_v5.tsv`. No number in the prose disagrees with a number a
script prints.

## Closed on 27 December

- Citations: 18 verified references, BibTeX for Zotero, five `[CITE:]`
  markers filled.
- Introduction and Abstract drafted.
- Inclusion rule stated: eight EAC member states plus Ethiopia, with the
  reason for Ethiopia given.
- **S4 closed.** Every accession searched against Europe PMC full text; ten
  source papers read in full; every row of `s4_worksheet.tsv` carries a
  selection statement and the basis for it.
- **Four reclassifications** and Results 6, 9, 10, 11 rerun. Published
  figures reproduced exactly first. Gradient 147-fold to 114-fold.
- **Methods gaps closed.** QC rule recovered from the data: 500 contigs or
  fewer. S5 defined as the QC-filtered union (n = 2,613).
- Figures 3 and 4 corrected (label collision, doubled ST prefix).

## Two findings that came out of closing S4

**Basis of the classification, by genome.** From methods read in full: 17
groups, 1,870 genomes (70.9%). Inferred from the BioProject description: 43
groups, 461 (17.5%). No source identified: 4 groups, 305 (11.6%). Derived by
`01_studies/make_supplementary.py`; quote what it prints.

**Measured error rate of classifying from archive records.** Of the 17
groups whose methods were read, two were misclassified: ET_referral_sepsis
(168 genomes, selection wrong) and unknown_carriage (27, design and
selection wrong). 2 of 17 groups, 195 of 1,870 genomes, 10.4%. Neither
error was visible in any archive field.

Both belong in the Results. The second in particular turns the paper's
central claim into a measurement rather than an argument.

## Remaining

1. **Subset read test.** `subset_jobs.tsv` is built: 54 runs, 20.0 GB. Run
   under tmux. Days, not hours. Fills the Abstract gap and two Results
   subsections.
2. **Gerald's reply** on whether "What this analysis got wrong" stays.
3. **Rotate the NCBI API key**: https://account.ncbi.nlm.nih.gov/settings/
4. Write the two new findings above into the Results.
5. Optional: sort panels a and b of figure 3 on a shared key.

## Watch items

- **Do not rerun `01_studies/add_metadata.py`** without checking it first. It
  reads and writes `master_table_v5.tsv`, and if it rebuilds `design` or
  `selection` it will silently undo the four reclassifications. Every figure
  would revert without erroring.
- **Two different "undeterminable" figures are in play.** Result 8 reports
  provenance undeterminable for 805 genomes, 23%. `checklist.py` reports 5
  groups with undeterminable *selection*, 44 genomes, 1.7%. S4 now adds a
  third: 305 genomes, 11.6%, unverifiable. All three are correct and measure
  different things. The Results must not let them be conflated.
- **Europe PMC was searched on 27 December 2026.** A rerun returns a
  different answer.
- Ask Gerald before making the repository public or posting about the work.
