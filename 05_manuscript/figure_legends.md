# Figure legends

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

**Figure 7. Flow of records from retrieval to analysis.** 3,510 records were retrieved from the European Nucleotide Archive and NCBI Pathogen Detection on 24–25 November 2026 and deduplicated on BioSample, yielding 85 BioProjects consolidated into 64 study groups. 2,636 records carried a deposited assembly and were genotyped; 874 did not and cannot be genotyped as retrieved. Of the genotyped corpus, 1,617 assemblies were generated centrally by NCBI and 1,019 were deposited by submitters; the 500-contig quality rule removed 23, all of them submitter-deposited and none of the 1,617. The read-only branch is sampled by a stratified subset of 54 runs whose download, assembly and unattempted outcomes are logged separately and reported per stratum.

**Figure 8. Read-level attrition by sampling design.** Outcome for each of the 54 runs selected for read-level retrieval, by the sampling design of the study that deposited
it, ordered by the proportion assembled. 48 assembled, 90.6% of the 53 that transferred, counting three from single-end data. The six that did not reach a successful assembly are split by the cause recorded against each: four Oxford Nanopore MinION deposits (median read lengths 2,582–5,338 bp),
which a short-read assembler cannot process; one run at approximately 7.3-fold
coverage; and one whose transfer did not complete within the retrieval budget.
Four of the twelve designs lost a run and the remaining eight lost none. The per-design denominators are four runs or fewer in several cases, so the pattern is read from which designs the long-read deposits sit in rather than from the proportions. Both failures in outbreak transmission and both in
methods development are long-read deposits. Neither sequencing platform nor
depth is selected on by the taxon-and-country archive query used to build this
corpus, so neither loss is visible in the record before the reads are
downloaded. Counts beside each bar are runs assembled out of runs attempted.

