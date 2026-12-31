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

## Scope of the genomic findings

Every genomic result below is computed on the **assembly-available subset**:
the 2,636 of 3,510 retrieved records that carry a deposited or
archive-generated assembly. This is treated as an explicitly defined
retrieval strategy in its own right, not as a complete corpus.

The remaining 874 records are deposited as reads only and have not been
assembled. **The effect of including them is unresolved.** Assembly
availability is reported separately, as results 5 and 13, because it is
itself structured by country and by depositor and is therefore a sampling
property rather than a neutral quality criterion. Nothing here establishes
what the read-only records would show if assembled, and no result should be
read as a statement about them.

### The read-only records are not a random slice

The 874 read-only BioSamples correspond to 1,006 sequencing runs, and they
are concentrated rather than spread. Counts by country and study design
(`subset_strata.tsv`):

| Design | ET | KE | RW | TZ | UG |
| --- | ---: | ---: | ---: | ---: | ---: |
| sepsis_cohort | 299 | 79 | 27 | 74 | 33 |
| carriage_survey | 0 | 23 | 0 | 252 | 3 |
| environmental | 0 | 3 | 0 | 3 | 80 |
| capacity_building | 0 | 19 | 0 | 0 | 0 |
| outbreak_transmission | 0 | 6 | 0 | 20 | 0 |
| methods_development | 16 | 0 | 2 | 0 | 0 |
| clinical_collection | 13 | 1 | 0 | 6 | 0 |
| routine_surveillance | 0 | 1 | 0 | 14 | 0 |
| one_health | 0 | 5 | 0 | 0 | 5 |
| comparative_genomics | 2 | 0 | 0 | 0 | 0 |
| case_report | 0 | 2 | 0 | 0 | 0 |
| unknown | 0 | 0 | 4 | 6 | 8 |

Ethiopian sepsis cohorts and Tanzanian carriage surveys dominate, and
Uganda's environmental records barely exist elsewhere. So the assembly
boundary is not noise: it removes particular kinds of study from particular
countries.

### Planned subset test

Rather than infer feasibility from one network path, a sample stratified by
country and design is drawn from the 1,006 runs — a fixed number per
non-empty stratum rather than proportionally, so that every stratum carries
a denominator (`subset_design.py`, `fetch_subset_ftp.py`). Download
failures, assembly failures and unattempted records are logged separately
and reported per stratum. At two runs per stratum the sample is 54 runs,
35.5 Gbp and 20.0 GB of FASTQ. At the measured 27 KiB/s that is about 8.6
days of continuous transfer, so the test runs under a fixed wall-clock
budget (`BUDGET_H`, default 120 h) with a four-hour cap on any single
transfer, and repeats passes until that budget expires (`subset_loop.sh`).
The repeat is not cosmetic. In the first design each run was attempted
once, with `aria2c --max-tries=3`; on a connection that drops every few
minutes no 300 MB transfer survived, and the first six runs all recorded
`DOWNLOAD_FAILED` after moving 100–220 MB each. Retries are now 20 with a
30 s wait, and `aria2c -c` resumes each partial file on the next pass, so
a run completes across however many passes it needs. When the budget expires, every run never reached is written to
`logs/subset_unattempted.tsv`, so the denominator is explicit rather than
inferred from what is missing. The result is therefore "N of 54 runs
completed in H hours at a measured rate", not a completed census. No claim
is made beyond the sampled records, and no claim at all about research
settings other than the one measured.

## Headline results

**1. No dominant lineage is identifiable.** Union dataset (n = 2,636):
ST17 156 (5.92%, CI 5.05–6.89), ST39 153 (5.80%, 4.94–6.77), ST147 145
(5.50%, 4.66–6.44). Three genomes separate first from second, eleven separate
first from third, and the intervals overlap almost entirely. Claims naming a
predominant East African lineage are not supported under any strategy.

**2. Which lineage appears to lead depends on the archive.** ENA alone gives
ST39, ST147, ST1741, ST17, ST397. Pathogen Detection alone gives ST17, ST307,
ST39, ST3296, ST14. Two of five are shared.

**3. Prevalences move less but still move.** ESBL carriage 88.09% (ENA) versus
79.31% (Pathogen Detection). Aerobactin 0.50% versus 1.62% — a 3.2-fold
difference in the marker that defines hypervirulence.

**4. Convergence spans three orders of magnitude across three defensible
definitions of the same genomes.** On a shared denominator of 2,636
assembly-available genomes: D1, ESBL or carbapenemase plus any of *ybt*,
*clb*, *iuc*, *rmp* — 43.97%; D2, ESBL or carbapenemase plus *iuc* or
*rmpADC* — 0.38%; D3, carbapenemase plus *iuc* or *rmpADC* — 0.08%, two
genomes. Component prevalences on the same denominator: ESBL 2,230 (84.60%),
carbapenemase 141 (5.35%), *ybt* 1,244 (47.19%), *clb* 5 (0.19%), *iuc* 25
(0.95%), *rmpADC* 19 (0.72%). The step from D1 to D2 comes from excluding
yersiniabactin, carried by 47% of genomes and not a hypervirulence marker on
its own. These are three published readings of one dataset, not three
estimates of one quantity; no definition is canonical, and a paper citing any
one of them is reporting its own definition as much as its data.

**5. Quality filters act on studies, not records.** Assembly availability
(Kenya 91.7%, Rwanda 10.0%), QC thresholds (all 23 failures are
submitter-built assemblies, 18 of them from one submitter; see result 13),
metadata completeness (19% of genomes but 30% of study groups). Each is
presented as a quality criterion; each is a sampling decision.

**6. Effective sample size is study count, not genome count.** The ESBL 95%
interval is 32.99 points wide at 10 contributing studies, 20.17 at 20, 10.27
at 30. The dominant ST is recovered in 12–17% of resamples up to 35 studies.

**7. No between-country comparison is valid.** Of ten pairs, eight have no
study sampling both. Tanzania–Uganda has arms of 5 and 4. Ethiopia–Tanzania
rests on one study clonal at both sites (Tanzania 78% ST1741, Ethiopia 77%
ST3296). Kenya–Uganda rests mainly on an MDR-selected global collection.

**8. Provenance is undeterminable for 23% of the dataset.** 805 genomes sit in
studies with no publication, contradictory publications, or no matchable
paper. These are disproportionately surveillance-programme and
capacity-building deposits — the records a reanalyst would default to treating
as unselected.

**9. Resistance prevalence is set by selection, not epidemiology.**
Carbapenemase ranges 114-fold across non-zero selection strata, and 47-fold
between the two strata that bracket the question most directly, unselected and
carbapenem-selected: 0.78% (ESBL-selected, n = 384, CI 0.16–2.27), 1.89%
(unselected, n = 1,163, 1.19–2.85), 9.54% (MDR-selected, n = 975,
7.77–11.56), 88.9% (carbapenem-selected, n = 18, 65.29–98.62). Any regional
carbapenemase estimate is a statement about who deposited.

The upper stratum carries a caveat stated here rather than left to a reader.
It is eighteen genomes, so its interval runs from 65.3% to 98.6%; and of
those eighteen, one has a source publication we could read, nine come from a
deposit with no publication at all, and the rest are classified from
BioProject titles. The direction of the gradient is not in doubt. Its upper
endpoint is neither precise nor independently verifiable.

**10. Design and selection are aliased, so the carriage-versus-invasive
contrast is not identifiable.** Cramer's V = 0.637 (χ² = 10,683, df = 150).
94.2% of carriage-survey genomes are ESBL-selected; 99.3% of sepsis-cohort
genomes are unselected. A Fisher test of ESBL between the two designs gives
OR = 0.14, p = 6.3e-17, but that difference cannot be attributed to design
rather than to screening, because the two are not separable here. This is a
limit on what these data can measure. It is not evidence that carriage and
invasive isolates do not differ biologically — a question this corpus cannot
address either way.

**11. Conditioning on everything the public record discloses removes none of
the disagreement between studies.** Within the five unscreened sepsis cohorts
(n = 722, all cohorts of living patients with clinically suspected sepsis, all
depositing unscreened isolates), ESBL ranges 48.3% (TZ_BSI) to 92.2% (MBIRA);
χ² = 95.8, df = 4, p = 7.68e-20. Leave-one-study-out over the full corpus
yields three different rank-1 sequence types across 54 leave-outs. Design and
selection as recorded therefore do not account for the spread. What does
account for it is not established here: unmeasured study-level factors,
genuine epidemiological differences between the settings, or both remain
compatible with these data.

Reaching those five required a correction worth recording. A sixth collection
classified here as a sepsis cohort is in fact post-mortem mortality
surveillance, sampling only children who died, and it carried the highest ESBL
prevalence of the original six at 92.7%. Sampling on death is sampling on
severity. Its own publication said so plainly; what hid it was this study's
design vocabulary, in which one `sepsis_cohort` category was wide enough to
hold two incompatible sampling frames.

**12. A name-based retrieval discards 48 confirmed complex members, and the
union recovers 46 of them.** ENA holds 179 East African *Klebsiella* records
whose submitted species name falls outside the complex — 120 *K. oxytoca*, 36
*K. michiganensis*, the rest scattered. Genotyping all 116 of those that have a
deposited assembly gives 48 genuine KpSC, 45 genuinely outside the complex and
23 that Kleborate cannot place at all. S1, an ENA query filtered on the species
name, drops all 48; S3, the union with Pathogen Detection, recovers 46 because
NCBI assigns taxonomy by ANI rather than accepting the submitted string. The
remaining 64 records have no assembly in either archive, so no one can check
them — and among records that no archive had already corrected, the
misannotation rate is 2 of 70, 2.9% (CI 0.3–9.9), which puts about two more
complex members in that uncheckable set. The effect is modest in count and
exact in kind: the archive you query decides which organisms you are looking at
before any analysis begins.

**13. Three fifths of the corpus was assembled by NCBI, not by the depositing
group, and a QC filter can only remove the other two fifths.** Pathogen
Detection assembles the reads it ingests, so 1,617 of 2,636 genomes (61.3%)
are NCBI-built assemblies whose BioProject lineage names only the umbrella
project PRJNA514245; the remaining 1,019 are assemblies the submitter built
and deposited. The split is country-structured — 95.6% of Ethiopian genomes
are NCBI-built against 3.4% of Ugandan — and the two pipelines do not produce
equivalent output: NCBI's assemblies carry 1.53× the N50 and 1.32× fewer
contigs, and **none of the 1,617 failed QC while 23 of 1,019 submitter
assemblies did** (Fisher exact p = 2.75e-10; submitter failure rate 2.26%,
CI 1.44–3.37). A QC threshold applied to these data therefore cannot remove
an NCBI-assembled genome. It can only remove a submitter-assembled one, and
so acts selectively on Uganda and Tanzania. Genotyping is unaffected — K
locus typeable 98.3% in both, O locus 99.6% against 99.5%, unassignable ST
5.38% against 5.99% — so this governs which genomes a filter retains, not what
the retained genomes are found to carry. "Assembly availability" is in large
part a record of which archive a submitter deposited to.

## Figures

![Figure 1](01_studies/figure1.png)

**Figure 1. The corpus is small, concentrated and unevenly documented.**
2,636 genomes from five countries, but Kenya supplies 1,355 of them and
Rwanda supplies 3. Rwanda has 30 deposited records; only 10% carry an
assembly, so a country drops out of every analysis here through a filter
presented as a quality criterion. The number of contributing studies, not
the number of genomes, is what limits every estimate that follows. **(a)** Genomes per country, with
the count of contributing study groups beside each bar. **(b)** Genomes per
study design (n ≥ 5). **(c)** Collection year, for the genomes resolvable to
one; the field is present for every record but resolves to a full date for
1,805 of 2,636. **(d)** Metadata completeness, counting a field as populated
only where it holds a usable value rather than a null marker — the difference
between this and a simple non-empty test is 14 percentage points on host.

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
S6 is built but not plotted here: Kleborate types only complex members, so the
records S6 adds have no comparable marker calls and pooling them would give
each marker a different denominator — the error this study exists to document.
S6 is reported in figure 6 instead. S4 is absent because it requires manual
accession harvesting from the source publications.

![Figure 3](01_studies/figure3.png)

**Figure 3. Resistance prevalence measures the selection criterion, and the
design contrast that would test this is unavailable.** Carbapenemase runs from
0.78% in ESBL-selected genomes to 88.9% in carbapenem-selected ones — a
114-fold range across non-zero strata, 47-fold if the comparison is restricted
to unselected against carbapenem-selected, and with no epidemiological content
either way. **(a)**
Carbapenemase and **(b)** ESBL prevalence by selection stratum, exact binomial
95% intervals, strata with n ≥ 10. ESBL-selected genomes sit at ~100% in panel
b by construction; that stratum is a positive control on the classification,
not a finding. **(c)** Design × selection composition, each row scaled to that
design's genomes. Stratum names are abbreviated in all three panels and
given in full in Methods: ESBL+4GC is ESBL and fourth-generation
cephalosporin selected, ESBL+FQ is ESBL and fluoroquinolone selected. The
near-block structure is the problem: 94.2% of
carriage-survey genomes are ESBL-selected and 99.3% of sepsis-cohort genomes
are unselected, so the two variables cannot be separated (Cramer's V = 0.637,
χ² = 10,683, df = 150). A carriage-versus-invasive difference measured in
these data cannot be attributed to design rather than to screening; whether
such a difference exists biologically is a question this corpus cannot
address.

![Figure 4](01_studies/figure4.png)

**Figure 4. Conditioning on everything the public record discloses leaves the
studies still disagreeing.** **(a)** Five sepsis cohorts, all cohorts of
living patients with clinically suspected sepsis, all unscreened: ESBL ranges
48.3% to 92.2% (n = 722; χ² = 95.8, df = 4, p = 7.68e-20). Exact binomial
intervals; the dashed line is the pooled estimate, which describes none of
them. Design and selection are held fixed across these five, so better
reporting of those two variables would not close the gap; the figure
establishes that the variation exists, not what causes it. A sixth collection
was removed on reading its methods: it is post-mortem mortality surveillance,
not a cohort of living patients, and it carried the highest ESBL prevalence of
the six. **(b)** Leave-one-study-out over the full
corpus: each point is one study group removed, coloured by which sequence type
then ranks first. Three different lineages take first place across 54
leave-outs — the identity of the region's leading clone is decided by which
laboratories happened to deposit. **(c)** Study-level rarefaction of
sequence-type richness, 200 permutations with a 95% envelope: the curve is
still climbing at 53 studies, so richness is governed by how many groups
contributed, not by how many genomes they sent.

![Figure 5](01_studies/figure5.png)

**Figure 5. The region's headline quantities are set by definitions and by
depositors, not by epidemiology.** **(a)** Convergence of resistance and
virulence under competing published definitions, log axis with exact
intervals: the same genomes support figures three orders of magnitude apart
depending on whether yersiniabactin counts, and no definition is canonical.
**(b)** Selection composition by country — no two countries were sampled the
same way, so a between-country difference has no sampling frame behind it.
**(c)** Share of each country's genomes contributed by its largest and
largest-two study groups: two depositors supply 47.7% of Kenya's genomes and
80.3% of Ethiopia's. A country comparison here is a comparison of four
laboratories.

![Figure 6](01_studies/figure6.png)

**Figure 6. Which archive you query decides which organisms you are looking
at.** 180 East African records carry an ENA species name outside the complex.
**(a)** Where they go once the genome is consulted: 48 are genuine complex
members, 45 are genuinely outside it, 23 cannot be assigned a species by
Kleborate at all, and 64 have no deposited assembly, so no one can check them.
An ENA query filtered on the submitted name — the conventional approach, and
this study's S1 — drops all 48. The union with Pathogen Detection (S3) recovers
46 of them, because NCBI assigns taxonomy by ANI rather than accepting the
submitted string; the remaining 2 were found only by genotyping here.
**(b)** The same records by submitted name, for names with n ≥ 3. The
misannotations are concentrated in *K. oxytoca*, the name most easily confused
with *K. variicola*. Among records no archive had already corrected the rate is
2 of 70, 2.9% (CI 0.3–9.9), so the 64 uncheckable records are expected to hide
about two more — a small count, but one that no reanalyst could discover
without assembling reads.

## The dataset, 2 December 2026

| | |
| --- | --- |
| Records retrieved, deduplicated on BioSample | 3,510 |
| With a deposited assembly, genotyped | 2,636 |
| Raw reads only | 874 (866 ENA, 8 Pathogen Detection) |
| Passing QC | 2,613 of 2,636 |
| BioProjects | 85 |
| Distinct study groups | 64 (53 with at least one assembly) |
| Resistance-selected before sequencing | 56.0% |
| Selection verified against published methods | 1,963 genomes (55.9%) |

Countries, all retrieved records: Kenya 1,478 · Tanzania 819 · Ethiopia 768 ·
Uganda 415 · Rwanda 30. Burundi, Somalia, South Sudan and DRC returned no
records in either archive.

Countries, genomes that reach analysis: Kenya 1,355 · Ethiopia 518 ·
Tanzania 466 · Uganda 294 · Rwanda 3. The gap between these two lists is
result 5.

Species (Kleborate): *K. pneumoniae* 2,363 · *K. variicola* 204 ·
*K. quasipneumoniae* 69.

Species concordance depends on which archive you ask. Agreement with NCBI is
100%, but the two are not independent: NCBI assigns taxonomy by ANI from the
same assemblies Kleborate reads. Agreement with ENA, whose names are
submitter-supplied, is not: 46 genomes in this corpus are filed in ENA as
*K. oxytoca* and genotype as *K. variicola*. Two further complex members sit
among the ENA-noncomplex records that Pathogen Detection never corrected
(result 12).

**Eleven of the 64 study groups have no assembly at all**, so they are absent
from every analysis in this repository. That is the same mechanism as result 5,
operating at the level of the study.

## What "complete" metadata means here

Completeness is usually reported as the share of records where a field is
non-empty. On this corpus that overstates usability in three ways, all of them
measured in `reporting_checklist.tsv`:

- **Null markers vary.** Missing values appear as empty strings, `not
  collected`, `missing`, `not applicable`, `unknown`, and as true nulls. A test
  that catches only some of these reports a field as complete when it is not.
  This repository's own checklist had that bug until 2 December; corrected,
  mean completeness is 97.6% for collection date, 85.5% for host and 79.0% for
  isolation source, each with study groups at 0%.
- **Granularity varies.** `collection_date` is present for every genome but
  resolves to a full date for only 1,805 of 2,636. 587 carry a year alone, 64 a
  year and month, and 180 are ranges such as `2019-10/2020-09` or other formats
  — those 180 have no single collection date.
- **Vocabulary is uncontrolled.** `isolation_source` holds 57 distinct strings
  for perhaps eight real categories: `blood` (547) and `Human blood sample`
  (168); `stool` (371) and `feces` (178); `wound` (103), `wound swab` (35) and
  `Wound/skin swab` (69). Source-stratified estimates depend on how a reanalyst
  normalises these, and no normalisation is canonical.

## Layout

    reads_*.tsv      ENA country queries
    inventory.py     dedup on BioSample, derive year and source
    clean.py         country normalisation, KpSC species filter
    ncbi_check/      Pathogen Detection comparison, union, species
    01_studies/      classifications, master tables, analyses, figures 1-5
    03_genomes/      assemblies, QC, Kleborate output
    04_reads/        read download and assembly pipeline
    environment.yml  pinned genotyping environment

Assemblies, raw reads and the Pathogen Detection metadata release are
gitignored. Every script that produced a table or figure is committed.

## Reproducing

    conda env create -f environment.yml -n kleb
    conda activate kleb
    amrfinder -u

- ENA Portal API, `result=read_run`, `tax_tree(570)`, per-country `country=`
- NCBI Pathogen Detection release `PDG000000012.2588` (181,572 records)
- Retrieval dates 24–25 November 2026
- Kleborate 3.2.4, kaptive 3.1.0, minimap2 2.31, AMRFinderPlus 4.2.7,
  AMRFinder database 2026-10-29.1, Python 3.11.18

**Environment note.** Kleborate 3.2.4 requires `kaptive<3.2`: Kaptive 3.2
renamed its `database` module to `db`, breaking the import. Kleborate also
needs `minimap2`, which its conda recipe does not pull in. Neither constraint
is documented upstream.

Because the archives grow, the release ID and retrieval dates are the
reproducibility anchor. A rerun will return a different dataset, which is one
of the points this study makes.

Figures are regenerated from `01_studies/master_table_v5.tsv`, which is v4
with four reclassifications applied from published methods read on
27 December 2026 (see `05_manuscript/results_revision.md`):

    cd 01_studies
    python3 figure1.py && python3 figure2.py && python3 figure3.py
    python3 figure4.py && python3 figure5.py && python3 checklist.py

## Status

*Updated 30 December 2026.*

### Done

| | |
| --- | --- |
| Retrieval and deduplication | 3,510 BioSamples from two archives, 24–25 November 2026 |
| Genotyping | 2,636 assemblies, 11h35m on one workstation, no HPC |
| Retrieval strategies built | S1, S2, S3, S5, S6, S7, S8 (all but S4) |
| Analyses | 13 results: lineage ranking, archive comparison, convergence definitions, filters, effective sample size, country pairs, provenance, selection gradient, design–selection aliasing, within-stratum heterogeneity, species-name retrieval, assembly provenance |
| Figures | 1 to 8, plus the reporting checklist |
| Manuscript | Abstract, Introduction, Methods, Results and Discussion all drafted in `05_manuscript/` |
| References | 74 entries in `kpsc_references.bib`; every DOI resolved and checked against its record |
| S4, the manual extraction | Closed 27 December. Every row of `s4_worksheet.tsv` carries a selection statement and the basis for it. This is the task the supervisor assigned, not the retrieval strategy of the same name |
| Methods gaps | Closed 27 December. QC rule is 500 contigs or fewer; S5 is the QC-filtered union (n = 2,613) |
| Author enquiries | Closed 27 December with supervisor approval. Discontinued and reported as a finding: for four study groups totalling 305 genomes (11.6%) the isolate-selection criterion could not be verified from the public records examined using the documented search strategy. Neither archive publishes submitter contacts and no corresponding author was identified |
| Supervisor review applied | 27 December. Results 9 and 10 separate their uncertainties and directions of change; Result 11 re-verified; the two Kenyan accessions merged with a BioSample overlap check; "unselected" qualified as unselected with respect to resistance within the study's own sampling frame; publication searches reported as search outcomes; the Discussion reframed so the misclassification is a limitation of our classification scheme, not inadequate reporting by the original investigators |
| Regression guard | `01_studies/check_table.py` asserts 2,636 rows and all four reclassifications, and is called from `_style.py`'s `load()`, so no script can run on a reverted table. Verified by `figure3.py` reproducing 114-fold and Cramér's V 0.637 |
| Throughput measured, and found to vary by more than an order of magnitude | 27 December, one connection, one day. Ad hoc checks first: 27 KiB/s from EBI and 28 KB/s from NCBI around midday, 1.42 MB/s from EBI at 16:40, roughly 35 KB/s by 17:40. Then the runner's own per-run figures, which supersede them because each is measured over a whole transfer: 1.12 MB/s, 777 KB/s, 217 KB/s, 81 KB/s and 74 KB/s across five runs between 17:00 and 19:00 — a 15-fold spread. Assemblies move at 4.9 MB/s throughout. Two earlier claims are withdrawn: that the bottleneck was specific to EBI's whole-file endpoint, and that reads move at 27–28 KB/s. The finding is the variance, not any single rate |
| Abstract | Gap closed 27 December with the measured transfer constraint. 307 words |
| Supplementary Table S1 | Built 27 December. 64 study groups with country, genome count, design, selection, basis of classification and source DOI. Generated by `01_studies/make_supplementary.py`, which also prints the basis-of-classification counts the manuscript quotes, so the table and the text cannot drift apart |
| Figure 7 | Record-flow diagram, retrieval through QC to the eight strategies, with the read-only branch and its outcome channels. `01_studies/figure7.py`, standalone, counts written into the script |
| Manuscript assembly | `build_manuscript.py` renders the whole paper to a single `.docx` with all eight figures, the reference list and Supplementary Table S1. Needs pandoc. A missing figure or section becomes a visible placeholder rather than a silent gap |
| Bibliography | Expanded 27 December from 18 to 57 references, every one cited in text and every DOI resolved against its Crossref record and checked for retraction. Six candidate DOIs resolved to unrelated papers and were discarded; three further entries were dropped rather than forced into the text. Expanded again on 28 December to 74, after searching PubMed one country at a time rather than by topic: Crossref keyword search had buried locally-led East African work, and the first pass under-represented the region as a result. `05_manuscript/reference_placement.md` records which section each supports, that none has been read in full, and which four carry correction notices |
| Scope justification | Drafted for the Introduction: why KpSC and why these nine countries, framed as conservative choices rather than convenient ones |
| Ethics statement | Drafted. Public archive data only; no approval required |
| Read retrieval shown to be feasible | 28 December. All 54 sampled runs downloaded, 19 GB in about fourteen hours, on a connection that dropped repeatedly. The earlier framing — that reads were effectively unobtainable from this setting — is withdrawn. What retrieval needed was a resumable client and an overnight window, not more bandwidth |
| Four pipeline faults found and fixed | 28 December. `shovill` was absent from a non-interactive shell's PATH, so all 54 runs failed instantly as command-not-found. `shovill` requires 8 GB and the machine offered 7.6, so no assembly could run until the VM memory ceiling was raised. `shovill` has no single-end option, so the 7 single-end runs printed its usage text; they now go to SPAdes directly. The per-pass transfer rate divided total bytes on disk by this pass's seconds, inflating resumed runs to impossible figures |
| Download integrity checked | 28 December. Six of 54 transfers completed to `aria2c`'s satisfaction but produced unreadable gzip, surfacing later as assembly failures and being misattributed to the data. Downloads are now verified with `gzip -t` before being recorded; a corrupt file is removed, logged as a download failure and refetched |
| S4, the retrieval strategy | Closed 27 December as a bound rather than executed. 40 of 64 groups have a source publication, holding 2,090 genomes, so a literature-first retrieval reaches at most 79.3% of the corpus |
| Subset read test | Completed 29 December. 48 of 54 runs assembled (88.9%). Six did not, each with a recorded cause: four long-read deposits (medians 2,582–5,338 bp), one run at ~7.3-fold coverage, one transfer unfinished within budget. Losses concentrate by sampling design — four of twelve designs lost a run, the other eight lost none |
| Three further pipeline faults found and fixed | 29 December. An unmatched shell glob passed a non-existent mate file to the assembler; assembler scratch defaulted to a tmpfs of half of RAM and filled; aria2c preallocation inflated byte and rate accounting. All three produced the same `zero contigs` message as a genuine failure |
| Supplementary Table S2 | Built 29 December by `04_reads/make_table_s2.py`: all 54 subset runs with accession, BioSample, country, design, outcome and cause. Prints its own totals so the table and the manuscript cannot drift apart |
| Figure 8 | Read-level attrition by sampling design. `04_reads/figure8.py`, generated from the outcome log rather than from hard-coded counts |
| Abstract | Finalised 29 December with the subset-test result. 323 words; the note in the file names the sentence to cut if the target journal caps at 250 |
| Corresponding author affiliation | Added 29 December: Department of Biological Sciences, University of Kabianga, Kericho, Kenya |
| Supervisor review of the subset test | 30 December. The `library_layout` claim was wrong and is corrected: all four long-read runs are declared SINGLE in both archives, so the field disagreed with the deposit for 3 of 54 runs (5.6%), not 7. The supervisor checked this independently |
| Sequencing platform established from the record | 30 December. All four long-read runs are Oxford Nanopore MinION and the failed Illumina run is a NextSeq 550, retrieved from the ENA portal API and recorded in `04_reads/logs/ena_layout_check.tsv`. The manuscript names the platform instead of inferring it from read length |
| Finding reframed | 30 December. `instrument_platform` is a structured ENA field returned on request, so the four long-read losses are a property of the retrieval query, which asked for taxon and country only, rather than of the record. Adding one field prevents all four. This is the paper's own thesis applied to the paper |
| File-naming asymmetry recorded | 30 December, the supervisor's observation. SRA-brokered single-file runs are served as `SRR33251907_1.fastq.gz`; ENA-native ones as `ERR8007839.fastq.gz`. Identical SINGLE declarations, two conventions, so a pipeline inferring pairing from filenames fails where the metadata is correct |
| Environmental failures paragraph | Kept, on the supervisor's instruction, with a sentence recording that all five were diagnosed, corrected and reassembled into the 48 |
| Affiliations | Complete 30 December. Both authors, with the second author's ORCID |
| Target journal and fee waiver | Settled 30 December. *Access Microbiology*, on the supervisor's recommendation. The APC is waived in full: the Microbiology Society applies a 100% automatic waiver to corresponding authors in Research4Life HINARI Group A countries, and Kenya is Group A. This follows the corresponding author's own affiliation, not an institutional agreement, and both authors are in Group A countries so no mixed-group rule applies. Two independent waiver routes apply, and only one discount may be used per submission. (a) Research4Life HINARI: Group A countries get a 100% waiver, Group B 50%; Kenya is Group A. (b) The Society's EIFL agreement: a 100% waiver for corresponding authors at institutions in 33 developing and transition-economy countries; the country list is in a linked PDF and Kenya's inclusion should be confirmed against it. The publishing-costs page read on 30 December 2026 lists Tier 1 (2027) at £1,097 and Tier 2 at £808, and gives no separate current price and no end date for either waiver. GM reports £997, currently shown as £734; that figure is not on the page as read and the discrepancy is unresolved - confirm before relying on either. Two conditions: the transaction must still be completed in Copyright Clearance Center, and any partial-waiver request must be made **at submission** through Editorial Manager, since later requests are not considered |
| NCBI API key | Rotated 30 December, before release. A scan of the full commit history found no credential value ever committed: the only matches are this README's own rows describing the key, not the key itself |
| Pre-release checks | 30 December. Internal drafting notes removed from the manuscript, including one addressed to the supervisor; commit history scanned for credentials; `LICENSE` (MIT) and `CITATION.cff` added |

**Two different things are called S4 in this project.** The *manual
extraction* is the worksheet linking each accession to its source
publication, assigned by the supervisor. The *retrieval strategy* is one of
the eight pre-specified corpora, assembled from accession lists in the
publications. Both are closed; they are described separately below.

**S4, the manual extraction, is closed.** Every BioProject accession was searched against Europe
PMC full text on 27 December 2026. 42 of 64 study groups have a citing
paper; for the remaining 22, no publication citing the queried accessions
was identified using this search strategy. That is the documented outcome
of a defined search, not evidence that no source paper exists: a paper that
does not cite its own accessions in indexed full text is invisible to it. 546 of 2,636
genomes (20.4%) sit in groups with no citing paper, dominated by
KE_poultry_onehealth (288) and UG_decade_surveillance (136). Ten source
papers have been read in full and their selection statements recorded.

**Four reclassifications followed from that reading**, and Results 6, 9, 10
and 11 were rerun. The published figures reproduced exactly before any
change, so before and after are comparable. Both are in
`05_manuscript/results_revision.md`. The selection gradient fell from
147-fold to 114-fold. The design–selection association moved in two
directions that are reported separately: overall Cramér's V fell slightly,
0.661 to 0.637, while the proportion of sepsis-cohort genomes drawn from
unscreened collections rose from 82.3% to 99.3%. Only the second is a
strengthening, and it concerns the sepsis category alone. Result 11 now
rests on five genuinely comparable cohorts, re-verified unchanged at n = 722.

### Not done

One item.

| Item | Position on 30 December 2026 | What closes it |
| --- | --- | --- |
| Repository release | Approved by the supervisor, conditional on the `library_layout` correction being in first. It is in, as of commit `d98f6d2`. *Access Microbiology* additionally requires the underlying data to be publicly available, so this is a submission requirement rather than a courtesy. | Make the repository public, tag `v1.0.0`, mint the Zenodo DOI, and cite it in the data availability statement. |

### Submission requirements, *Access Microbiology*

Recorded so that formatting is not rediscovered at submission. Confirm each
against the journal's current checklist before uploading.

- A single Word file with **line numbers**, plus title page, abstract, main
  text and references.
- **Figures inside the main manuscript file** — unusual, and what
  `build_manuscript.py` already produces.
- A clean version and a tracked-changes version.
- Underlying data publicly available, which the Zenodo DOI satisfies.
- Peer review at this journal is open: the article and its review history are
  posted publicly throughout. Everything in the submitted draft, including the
  paragraph on our own environmental failures, is public from submission
  rather than from acceptance.

### Notes on the data and its limits

- **S6** is done for the 116 records that can be checked (result 12). The 64
  without a deposited assembly cannot be genotyped by anyone and are
  reported as a bucket of their own rather than assumed correct.
- **Citing an accession is not the same as being its source study.** Europe
  PMC returns papers that reference a deposit, including software papers and
  reanalyses. One retracted paper surfaced this way and is excluded. Candidate
  papers still require reading before a row is closed.
- **The 874 read-only records.** These carry no deposited assembly and so are
  absent from the genotyped corpus. An earlier version of this note held that
  transfer throughput made them effectively unobtainable; the subset test
  falsifies that and the claim is withdrawn. 48 of 54 sampled runs were
  retrieved and assembled on the same connection, given a resumable client and
  an overnight window. What the test did establish is that retrieval is slow
  and uneven — rates varied more than an order of magnitude within a day, and
  one 1.3 GB run stalled at 1–4 kB/s — and that assembling from reads loses
  records for reasons the archive record does not disclose: sequencing
  platform, sequencing depth, a `library_layout` field that disagreed with the
  deposit for 3 of 54 runs, and inconsistent file naming between SRA-brokered
  and ENA-native single-file deposits. See the read-level subset test section below.


- **No author enquiries were sent, and this is reported rather than left
  pending.** Neither NCBI nor ENA publishes submitter contact details, and we
  did not pursue institutional contacts. For four study groups totalling 305
  genomes (11.6%) the selection criterion is therefore unverifiable from the
  public record rather than merely unverified: KE_poultry_onehealth (288),
  KE_NairobiRiver_CRE (9), TZ_NDM5 (6) and UG_carbapenem_resistant (2). Two
  groups once on this list were resolved by reading instead: TZ_SeqAfrica_RRH
  by the SeqAfrica programme paper (10.3389/fpubh.2025.1716498) and
  KE_MDR_clinical by Emerging Infectious Diseases 2024
  (10.3201/eid3014.240370), which cites its accession and that of
  UG_tertiary_MDR.

- **Basis of the selection classification, by genome.** From methods read in
  full: 17 groups, 1,870 genomes (70.9%). Inferred from the BioProject
  description: 43 groups, 461 genomes (17.5%). No source identified: 4
  groups, 305 genomes (11.6%). These are derived in one place,
  `01_studies/make_supplementary.py`, which writes Supplementary Table S1 and
  prints the counts; the manuscript quotes what that script prints, so the
  two cannot drift apart. An earlier version of this note gave 12 groups and
  1,372 genomes (52.0%) from the worksheet's `flag` column, which had not
  been updated after three groups were resolved by reading
  (ET_referral_sepsis, TZ_SeqAfrica_RRH, KE_MDR_clinical); that figure could
  not be reproduced from the repository and is withdrawn. `date_read` is a
  sign-off column, filled only where ODM has read the paper personally.

- **Measured error rate of classification from archive records.** Of the 17
  study groups whose published methods were read in full, two had been
  misclassified from the archive record alone: ET_referral_sepsis (168
  genomes, selection wrong) and unknown_carriage (27 genomes, design and
  selection both wrong). That is 2 of 17 groups and 195 of 1,870 genomes,
  10.4%. Both errors were found only by reading, and neither was visible in
  any archive field. The denominator is whatever `make_supplementary.py`
  prints, so this rate can be regenerated rather than taken on trust.
- **The four reclassifications are guarded in code, not by this note.**
  `01_studies/check_table.py` asserts that each is present in
  `master_table_v5.tsv`, and `_style.py`'s `load()` calls it, so any script
  that reads a reverted table fails immediately with a named error instead of
  silently redrawing the old numbers. Run it directly at any time:
  `python3 01_studies/check_table.py`. The risk it guards against is
  `add_metadata.py`, which reads and writes the same table and would undo the
  reclassifications if it rebuilds `design` or `selection` from a
  classification file.

## Read-level subset test

Most of this repository analyses genomes that reached an assembly. A corpus
built from reads instead loses records before that point, and the subset test
measures how many and why.

54 runs were drawn across the sampling designs and countries in the corpus,
downloaded with `aria2c` and assembled with shovill (SPAdes for single-end
data). **48 assembled (88.9%).** Six did not, and each carries a recorded
cause rather than a bare outcome:

| cause | runs | detail |
|---|---|---|
| long-read deposit | 4 | Oxford Nanopore MinION, medians 2,582–5,338 bp; a short-read assembler cannot process them |
| coverage too low | 1 | Illumina 148 bp, ~7.3-fold; below what genome-size estimation needs |
| transfer incomplete | 1 | ~1.3 GB at 1–4 kB/s, not finished within the budget |

The losses concentrate by sampling design. Four of the twelve designs lost a
run and each assembled at 75% or below; the other eight lost nothing. Outbreak
transmission and methods development lost 2 of 4 each, and in both every
failure is a long-read deposit — which follows from practice, since long reads
resolve plasmid context. Neither platform nor depth is selected on by a
taxon-and-country archive query, so neither loss is visible before the reads
are on disk.

ENA's `library_layout` field disagreed with the files actually deposited for
**3 of 54 runs (5.6%)** — single-file deposits labelled PAIRED. The four
long-read runs are correctly declared SINGLE in both ENA and NCBI and carry
`instrument_platform = OXFORD_NANOPORE`, which the ENA portal returns on
request; they fail because our query did not ask for platform, not because
the record was wrong. Verified against the ENA portal API on 30 December and
recorded in `04_reads/logs/ena_layout_check.tsv`. Separately, the two SRA-brokered
long-read runs deposit a single file with a `_1` suffix where ENA-native
single-file runs carry none, so a pipeline inferring pairing from filenames
fails even where the declaration is accurate.

### Scripts

| Script | Does |
|---|---|
| `04_reads/subset_run.sh` | One pass: download, validate, assemble, record an outcome per run |
| `04_reads/subset_loop.sh` | Repeats passes until the stored budget expires |
| `04_reads/subset_status.sh` | Current state of each run, loop liveness, budget left |
| `04_reads/read_length_survey.sh` | Median read length per run; identifies long-read deposits |
| `04_reads/record_long_reads.sh` | Records long-read runs as unassemblable with their cause |
| `04_reads/reclaim_space.sh` | Frees reads for runs that already assembled (dry run by default) |
| `04_reads/recover_after_power_loss.sh` | Clears partial state after an unclean shutdown |
| `04_reads/make_table_s2.py` | Supplementary Table S2 from the outcome log |
| `04_reads/figure8.py` | Figure 8, attrition by sampling design |

### Three faults worth knowing about

The runner was corrected three times during this test, and each fault produced
the same `zero contigs` message as a genuine assembly failure:

1. An unmatched shell glob left the literal pattern in a variable, so a
   non-existent mate file was passed to the assembler. Runs are now routed by
   the files present on disk, not by the declared layout.
2. Assembler scratch defaulted to `/tmp`, which on WSL2 is a tmpfs of half of
   RAM. SPAdes filled it and died with `No space left on device` while the
   1 TB disk was 92% free. Scratch now goes to `./.asmtmp`.
3. aria2c preallocates files, so `du -sb` counted the full size the moment a
   transfer began, inflating byte and rate accounting. Now
   `--file-allocation=none`.

This is why the manuscript recommends recording a cause against each failure:
the message alone does not distinguish a property of the data from a property
of the machine.
