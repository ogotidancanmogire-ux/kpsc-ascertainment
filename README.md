# kpsc-ascertainment

**How do retrieval strategy and study sampling influence conclusions drawn
from public East African *Klebsiella pneumoniae* species complex genomes?**

Duncan Ogoti · supervisor Dr Gerald Mboowa

---

## The question

Published analyses of public KpSC genomes from East Africa report lineage
distributions, resistance prevalence and virulence profiles without accounting
for how those genomes entered the archives. This study treats retrieval as an
exposure and the surveillance estimate as the outcome: the same estimates are
recomputed under eight pre-specified retrieval strategies, and the range each
estimate takes is reported.

It makes no claim about the true prevalence of anything in East African
*Klebsiella* populations. Every figure is a property of deposited genomes under
a stated retrieval strategy.

## Headline result so far

**The dominant lineage depends on which archive you queried.**

| Rank | S1 (ENA only, n=1,587) | S3 (union, n=2,636) |
| --- | --- | --- |
| 1 | ST39 | ST17 |
| 2 | ST147 | ST39 |
| 3 | ST1741 | ST147 |
| 4 | ST17 | ST307 |
| 5 | ST397 | ST14 |

Two of five sequence types are replaced and none holds the same rank. Capsule
locus ranking shifts the same way (KL104 6.5% to 4.1%). Prevalence estimates
are more robust: ESBL carriage moves 88.1% to 84.6%, while carbapenemase
carriage, virulence loci and species composition are stable.

## The dataset, as of 2 December 2026

| | |
| --- | --- |
| Records retrieved, deduplicated on BioSample | 3,510 |
| With a deposited assembly | 2,636 |
| Raw reads only | 874 (866 ENA, 8 Pathogen Detection) |
| Passing QC | 2,613 of 2,636 (23 failed) |
| Contributing BioProjects | 85 |
| Distinct study groups | 65 |
| Resistance-selected before sequencing | 55.6% (provisional) |

Countries: Kenya 1,478 · Tanzania 819 · Ethiopia 768 · Uganda 415 · Rwanda 30.
Burundi, Somalia, South Sudan and DRC returned no records in either archive.

Species (Kleborate, 2,636 genotyped): *K. pneumoniae* 2,363 ·
*K. variicola* 204 · *K. quasipneumoniae* 69. Concordance with archive
metadata is 100%, but the two are not independent: NCBI assigns taxonomy by
ANI from the same assemblies.

## Other findings

**Neither archive is a superset of the other.** 1,928 isolates appear in both,
525 only in ENA, 1,057 only in Pathogen Detection.

**BioProject counts overstate independence by 25%.** 85 BioProjects resolve to
65 study groups; one Western Kenyan study is split across 15 projects.

**Most between-country comparisons are not identifiable.** Six study groups
sampled more than one country, covering four of the ten possible country
pairs. For the other six pairs there is no within-study contrast, so country
and study cannot be separated.

**Assembly availability differs by country and study design.** It ranges from
Kenya 91.7% to Rwanda 10.0%, and from routine surveillance 98.8% to methods
development 9.5%. Restricting to deposited assemblies moves Kenya from 42.1%
of the dataset to 51.4%. This association does not by itself establish a
missing-not-at-random mechanism.

**QC failures concentrate within one contributor.** Of 23 failures, all
breached contig count and 14 also N50; length and GC excluded none. Eighteen
come from one submitter (13.7% of its 131 genomes against 0.2% of the rest).
That contributor sampled particular countries and studies, so contributor and
geography cannot be separated here.

**Free-text fields fragment.** Country, isolation source and species each
carry optional extra detail that splits categories under exact matching —
nine raw species labels collapse to four real species.

## Layout

    reads_*.tsv       ENA country queries
    inventory.py      dedup on BioSample, derive year and source
    clean.py          country normalisation, KpSC species filter
    ncbi_check/       Pathogen Detection comparison, union, species
    01_studies/       classifications, master tables, checkpoint
    03_genomes/       assemblies, QC, Kleborate output
    environment.yml   pinned genotyping environment

Assemblies (14 GB), raw reads and the Pathogen Detection metadata release are
gitignored. Every script that produced a table is committed.

## Reproducing

    conda env create -f environment.yml -n kleb
    conda activate kleb
    amrfinder -u

Fixed parameters:

- ENA Portal API, `result=read_run`, `tax_tree(570)`, per-country `country=`
- NCBI Pathogen Detection release `PDG000000012.2588` (181,572 records)
- Retrieval dates 24-25 November 2026
- Kleborate 3.2.4, kaptive 3.1.0, minimap2 2.31, AMRFinderPlus 4.2.7,
  AMRFinder database 2026-10-29.1, Python 3.11.18

**Environment note.** Kleborate 3.2.4 requires `kaptive<3.2`: Kaptive 3.2
renamed its `database` module to `db`, breaking the import. Kleborate also
needs `minimap2`, which its conda recipe does not pull in. Both constraints
are undocumented upstream.

Because the archives grow, the release ID and retrieval dates are the
reproducibility anchor. A rerun will return a different dataset, which is one
of the points this study makes.

## Status

Phase 0 and 1 complete; genotyping done (11h35m, one workstation, no HPC).
S1 vs S3 checkpoint passed. Outstanding: verify culture-selection
classifications against documented methods, assess feasibility of assembling
the 874 read-only records, build strategies S2 and S4-S8, leave-one-study-out
and study-level rarefaction.

Selection percentages are provisional pending methods verification.
