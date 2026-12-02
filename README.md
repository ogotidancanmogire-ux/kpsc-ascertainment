# kpsc-ascertainment

**How do retrieval strategy and study sampling influence conclusions drawn
from public East African *Klebsiella pneumoniae* species complex genomes?**

Ogoti Duncan Mogire · supervisor Dr Gerald Mboowa

## The question

Published analyses of public KpSC genomes from East Africa report lineage
distributions, resistance prevalence and virulence profiles without accounting
for how those genomes entered the archives. This study treats retrieval as an
exposure and the surveillance estimate as the outcome.

It makes no claim about true prevalence in East African *Klebsiella*
populations. Every figure is a property of deposited genomes under a stated
retrieval strategy.

## Headline results

**1. No dominant lineage is identifiable.** Union dataset (n = 2,636):
ST17 156 (5.92%, CI 5.05-6.89), ST39 153 (5.80%, 4.94-6.77), ST147 145
(5.50%, 4.66-6.44). Three genomes separate first from second, eleven separate
first from third, and the intervals overlap almost entirely. Claims naming a
predominant East African lineage are not supported under any strategy.

**2. Which lineage appears to lead depends on the archive.** ENA alone gives
ST39, ST147, ST1741, ST17, ST397. Pathogen Detection alone gives ST17, ST307,
ST39, ST3296, ST14. Two of five are shared.

**3. Prevalences move less but still move.** ESBL carriage 88.09% (ENA) versus
79.31% (Pathogen Detection). Aerobactin 0.50% versus 1.62% - a 3.2-fold
difference in the marker that defines hypervirulence.

**4. Convergence spans 579-fold across three defensible definitions.**
ESBL/carbapenemase plus any of *ybt*, *clb*, *iuc*, *rmp*: 43.97%. Plus *iuc*
or *rmpADC* only: 0.38%. Carbapenemase plus *iuc* or *rmpADC*: 0.08%, two
genomes. The 116-fold step comes from excluding yersiniabactin alone, present
in 47% of genomes and not a hypervirulence marker.

**5. Quality filters act on studies, not records.** Assembly availability
(Kenya 91.7%, Rwanda 10.0%), QC thresholds (18 of 23 failures from one
submitter), metadata completeness (19% of genomes but 30% of study groups).
Each is presented as a quality criterion; each is a sampling decision.

**6. Effective sample size is study count, not genome count.** The ESBL 95%
interval is 32.99 points wide at 10 contributing studies, 20.17 at 20, 10.27
at 30. The dominant ST is recovered in 12-17% of resamples up to 35 studies.

**7. No between-country comparison is valid.** Of ten pairs, eight have no
study sampling both. Tanzania-Uganda has arms of 5 and 4. Ethiopia-Tanzania
rests on one study clonal at both sites (Tanzania 78% ST1741, Ethiopia 77%
ST3296). Kenya-Uganda rests mainly on an MDR-selected global collection.

**8. Provenance is undeterminable for 23% of the dataset.** 805 genomes sit in
studies with no publication, contradictory publications, or no matchable
paper. These are disproportionately surveillance-programme and
capacity-building deposits - the records a reanalyst would default to treating
as unselected.

![Figure 2](01_studies/figure2.png)

**Figure 2. Retrieval strategy changes what the archives appear to show.**
Estimates computed on 2,636 assembly-available East African KpSC genomes,
genotyped identically with Kleborate 3.2.4 and AMRFinderPlus 4.2.7 (database
2026-10-29.1). **(a)** Prevalence of four genomic markers under five retrieval
strategies, with exact binomial 95% confidence intervals; S1 (blue) is the
conventional single-archive approach used as reference. S1 = ENA country-field
query (n = 1,587); S2 = NCBI Pathogen Detection only (n = 1,049); S3 = union of
both, deduplicated on BioSample (n = 2,636); S7 = S3 restricted to
*K. pneumoniae sensu stricto* (n = 2,363); S8 = S3 restricted to records with
collection date, host and isolation source all populated (n = 2,146).
**(b)** The five most frequent sequence types under each strategy, ranked by
count; a gap means the lineage fell outside the top five under that strategy.
Strategies S4 and S6 are not shown; they require retrieval not yet performed.

## The dataset, 2 December 2026

| | |
| --- | --- |
| Records retrieved, deduplicated on BioSample | 3,510 |
| With a deposited assembly, genotyped | 2,636 |
| Raw reads only | 874 (866 ENA, 8 Pathogen Detection) |
| Passing QC | 2,613 of 2,636 |
| BioProjects | 85 |
| Distinct study groups | 65 |
| Resistance-selected before sequencing | 56.0% |
| Selection verified against published methods | 1,963 genomes (55.9%) |

Countries: Kenya 1,478 · Tanzania 819 · Ethiopia 768 · Uganda 415 · Rwanda 30.
Burundi, Somalia, South Sudan and DRC returned no records in either archive.

Species (Kleborate): *K. pneumoniae* 2,363 · *K. variicola* 204 ·
*K. quasipneumoniae* 69. Concordance with archive metadata is 100%, but the
two are not independent: NCBI assigns taxonomy by ANI from the same assemblies.

## Layout

    reads_*.tsv       ENA country queries
    inventory.py      dedup on BioSample, derive year and source
    clean.py          country normalisation, KpSC species filter
    ncbi_check/       Pathogen Detection comparison, union, species
    01_studies/       classifications, master tables, analyses, figure 2
    03_genomes/       assemblies, QC, Kleborate output
    04_reads/         read download and assembly pipeline
    environment.yml   pinned genotyping environment

Assemblies, raw reads and the Pathogen Detection metadata release are
gitignored. Every script that produced a table or figure is committed.

## Reproducing

    conda env create -f environment.yml -n kleb
    conda activate kleb
    amrfinder -u

- ENA Portal API, `result=read_run`, `tax_tree(570)`, per-country `country=`
- NCBI Pathogen Detection release `PDG000000012.2588` (181,572 records)
- Retrieval dates 24-25 November 2026
- Kleborate 3.2.4, kaptive 3.1.0, minimap2 2.31, AMRFinderPlus 4.2.7,
  AMRFinder database 2026-10-29.1, Python 3.11.18

**Environment note.** Kleborate 3.2.4 requires `kaptive<3.2`: Kaptive 3.2
renamed its `database` module to `db`, breaking the import. Kleborate also
needs `minimap2`, which its conda recipe does not pull in. Neither constraint
is documented upstream.

Because the archives grow, the release ID and retrieval dates are the
reproducibility anchor. A rerun will return a different dataset, which is one
of the points this study makes.

## Status

Objectives 1 to 3 have results. Genotyping complete (11h35m, one workstation,
no HPC). Strategies S1, S2, S3, S7 and S8 built; S4 and S6 need fresh
retrieval. Leave-one-study-out, study-level rarefaction, country-pair
decomposition and the clonality screen are done. Figure 2 is drafted.

Outstanding: build S4 and S6; assemble the 874 read-only records and re-run
the panel on the full 3,505; write to the submitting authors of the four
largest unverifiable collections; remaining figures and the reporting
checklist.
