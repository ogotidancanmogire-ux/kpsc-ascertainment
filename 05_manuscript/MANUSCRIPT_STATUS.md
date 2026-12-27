# Manuscript status

*Updated 27 December 2026.*

**Title.** How do retrieval strategy and study sampling influence
conclusions drawn from public East African *Klebsiella pneumoniae*
species complex genomes?

## Sections

| Section | File | Words | State |
|---|---|---|---|
| Abstract | — | — | Not started. Write last. |
| Introduction | `introduction_draft.md` | ~900 | First draft |
| Methods | `methods_draft.md` | ~1,200 | First draft; two gaps below |
| Results | `results_draft.md` | ~1,400 | First draft; two subsections held open |
| Discussion | `discussion_draft.md` | ~1,700 | First draft; one optional subsection |
| References | `references.md` | 8 refs | Verified; 6 tool citations still to add |

## Open items, in order of how much they block submission

1. **S4 manual extraction.** Assigned by the supervisor. Fill
   `s4_worksheet.tsv` (65 study groups) and build `s4_accessions.tsv`.
   Priority by genome count: KE_poultry_onehealth (288),
   ET_referral_sepsis (168), UG_decade_surveillance (136),
   KE_MDR_clinical (97), UG_tertiary_MDR (69), TZ_SeqAfrica_RRH (60).
   TZ_SeqAfrica_RRH is now answered by Nilsson et al. 2025.
2. **Subset read test.** Set `PER_STRATUM = 2` in
   `04_reads/subset_run.sh` (~50 runs, ~20 GB) and run under tmux on a
   good connection. Result fills the held-open Results subsection and
   the Limitations paragraph.
3. **Methods gaps.** QC thresholds applied; definition of strategy S5.
4. **Author enquiries.** Two outstanding: University of Liverpool
   (PRJNA1329013) and Makerere University Walter Reed Program
   (PRJNA1491060). No submitter emails are published by NCBI or ENA.
5. **Abstract.** Write once 1-3 are closed.
6. **Supervisor decision.** Whether to keep the Discussion subsection
   "What this analysis got wrong". Recommendation is to keep it.

## Housekeeping

- Rotate the NCBI API key exposed in earlier screenshots:
  https://account.ncbi.nlm.nih.gov/settings/
- Ask the supervisor before any public posting about this work.
