# Methods

*Draft, 27 December 2026. Journal-agnostic; trim the Reproducibility
subsection first if a word limit bites. Square brackets mark values to
confirm or decisions still open.*

## Study design

We treated retrieval strategy as an exposure and the resulting
surveillance estimate as the outcome. Rather than asking what publicly
deposited *Klebsiella pneumoniae* species complex (KpSC) genomes from
East Africa show, we asked whether what they show depends on how they
were obtained. Eight retrieval strategies were specified in advance
(S1–S8, below), each representing a defensible choice an analyst might
make, and every downstream estimate was computed under each strategy.

The study makes no claim about true prevalence in East African
*Klebsiella* populations. Every figure reported is a property of
deposited genomes under a stated retrieval strategy.

## Data retrieval

Records were retrieved on 24–25 November 2026 from two archives.

### Inclusion rule

"East Africa" was defined before retrieval as the eight member states of
the East African Community — Burundi, the Democratic Republic of the
Congo, Kenya, Rwanda, Somalia, South Sudan, Tanzania and Uganda — plus
Ethiopia, giving nine countries queried. Ethiopia is not an EAC member
state. It was included on the grounds that it shares the region's
referral and laboratory networks, its principal referral hospitals
participate in the same multi-country sepsis and surveillance
collaborations as those of the EAC states, and excluding it would have
removed one of only five countries in the region with any deposited
KpSC genomes. We state this explicitly because the rule is partly
pragmatic: a definition chosen with knowledge of where the data lie is
defensible when declared and not otherwise. Readers who prefer a strict
EAC definition can remove the 518 Ethiopian records; our analyses are
reported per country throughout, so the effect of doing so can be read
off directly.

### Queries

From the European Nucleotide Archive (ENA) [@ocathail2024ena] we queried
the Portal API [@enaportal] with `result=read_run` and `tax_tree(570)`, restricting by the
`country` field to each of the nine countries. From NCBI Pathogen
Detection [@ncbipd] we used release `PDG000000012.2588` (181,572 records),
filtering on the geographic location field for the same countries.

Because both archives grow continuously, the Pathogen Detection release
identifier and the retrieval dates are the reproducibility anchor: a
rerun returns a different dataset, which is itself one of this study's
findings.

Records were deduplicated on BioSample accession, yielding 3,510
distinct biological samples. Burundi, Somalia, South Sudan and the
Democratic Republic of the Congo returned no records in either archive.

Species membership was assigned from the archive's submitted
`scientific_name` using a name list covering *K. pneumoniae*,
*K. variicola*, *K. quasipneumoniae*, *K. quasivariicola* and
*K. africana*. Records whose submitted name fell outside this list were
retained separately and examined under strategy S6 (below), because
species assignment in the archive is submitter-supplied and is not
revised when the genome contradicts it.

## Genome availability and assembly provenance

Of the 3,510 deduplicated records, 2,636 carried a deposited assembly
and 874 were deposited as sequencing reads only, corresponding to 1,006
sequencing runs. All genomic analyses reported here were computed on
the assembly-available subset, which is treated as an explicitly defined
retrieval strategy in its own right rather than as a complete corpus.
The effect of including the read-only records is unresolved and is
reported as such. Figure 7 traces the flow of records from retrieval
through deduplication and quality control to the eight strategies, with
the read-only branch and its outcome channels shown separately.

### Subset read test

To characterise whether the read-only records could be recovered rather
than assume it either way, a subset was sampled from the 1,006 runs,
stratified by country and sampling design. A fixed number of runs was
drawn per non-empty stratum rather than a proportional sample, so that
every stratum carries a denominator; at two runs per stratum the sample
is 54 runs, 35.5 Gbp and 20.0 GB of compressed FASTQ. Runs were
retrieved from the ENA FTP endpoints over HTTPS with `aria2c` v1.37.0.
Of the 54 runs, 47 were paired and were assembled with `shovill` v1.1.0
[@shovill], which wraps SPAdes [@bankevich2012spades]; the remaining 7
were single-end, which `shovill` does not accept, and were assembled
with SPAdes v3.15.5 directly [@bankevich2012spades]. The two paths use
the same assembler and differ in that the single-end runs bypass
`shovill`'s read-stitching step; they are recorded distinctly in the
outcome log.

Transfers were verified before use. A connection that drops repeatedly
forces `aria2c` to resume partial files, and a resumed transfer can
complete to the client's satisfaction while leaving a truncated or
otherwise unreadable archive. Each downloaded file is therefore tested
with `gzip -t` before assembly is attempted; a file that fails is
deleted, recorded as a download failure and refetched on a later pass.
Without this check such files reach the assembler and are logged as
assembly failures, which attributes a transfer fault to the data.

Five outcomes are logged separately for every run and reported per
stratum: assembled from paired reads, assembled from single-end reads,
download failed, assembly failed, and not attempted. Each failure is
recorded with a cause rather than as a bare outcome, for the reason given
in Results: the assembler reports only that no contigs were produced, and
that message is identical whether the cause lies in the deposited data or
in the environment the analysis ran in.

Three procedures follow from this. First, reads are routed to a paired or
single-end assembler according to the files actually present on disk rather
than according to the archive's `library_layout` field, which disagreed with
the deposit for 3 of 54 runs. Routing on files rather than on the declaration
is necessary for a second reason as well: file naming is not uniform, and a
single-file SRA-brokered run is served with a `_1` suffix where an ENA-native
one carries none, so a pipeline that infers pairing from filenames fails on
runs whose declaration was accurate. The declared layout, sequencing platform
and instrument model of every run that failed were retrieved from the ENA
portal API after the fact and are recorded in
`04_reads/logs/ena_layout_check.tsv`; the long-read runs are reported by
platform rather than inferred from read length. Second, the median read length
of each run is measured from the first 2,000 reads of its first file before
assembly is attempted, which identifies long-read deposits that a short-read
assembler cannot process; these are recorded as unassemblable with their
measured read length rather than retried. Third, assembler scratch is
written to persistent disk rather than to the default temporary directory,
which on the workstation used here was a memory-backed filesystem limited to
half of system memory; assemblies that exhaust it fail with a message
indistinguishable from a genuine assembly failure.
Local compute, not only transfer, constrained what was possible: the
assembler requires a minimum of 8 GB of addressable memory and the
workstation made 7.6 GB available, so no assembly could run at all until
the virtual machine's memory ceiling was raised. We note this because a
reanalyst's capacity to use read-level data depends on local resources
as well as on the archive, and the former is rarely reported. The work was carried out on a personal workstation without institutional computing support, which is the setting these figures describe.
Because retrieval throughput on the available connection was found to
vary by more than an order of magnitude within a single day, the test
runs under a fixed wall-clock budget rather than to completion, and runs
not reached within that budget are recorded explicitly rather than left
implicit in what is missing. The result is therefore the number of runs
completed within a stated period at a measured transfer rate, not a
census. Transfer rates are reported as measured on one connection on
stated dates and are not offered as evidence about throughput in other
settings. Of the 54 runs attempted, 48 assembled, one did not complete its transfer within the budget, and five could not be assembled; the outcomes and their causes are reported in Results.

Assembly provenance was determined from the assembly report's
`bioprojectLineage` field. Assemblies generated centrally by NCBI
Pathogen Detection carry the umbrella project PRJNA514245 ("Pathogen
Detection Assembly Project") and never name the submitter's own
BioProject; assemblies deposited by the originating group carry that
group's BioProject. Of the 2,636 assemblies, 1,617 (61.3%) were
generated by NCBI and 1,019 by the depositing group.

## Genotyping

All assemblies were genotyped identically with Kleborate v3.2.4
[@lam2021kleborate] using
the `kpsc` preset, which incorporates Kaptive v3.1.0
[@lam2022kaptive; @wick2018kaptive] for
capsule (K) and lipopolysaccharide (O) locus typing and AMRFinderPlus
v4.2.7 [@feldgarden2021amrfinderplus] with database release 2026-10-29.1
for acquired resistance determinants.
Kaptive was pinned below v3.2 because v3.2 renames its `database` module
to `db`, breaking the import in Kleborate v3.2.4; `minimap2` v2.31 [@li2018minimap2] was
installed explicitly because Kleborate's conda recipe does not pull it
in. Neither constraint is documented upstream. The full environment is
pinned in `environment.yml`.

Assembly quality was assessed from contig count, N50, total assembly
length, GC content and ambiguous base count. A single exclusion rule was
applied: assemblies of more than 500 contigs were failed. 2,613 of 2,636
assemblies passed. All 23 failures were assemblies deposited by the
originating group and none were NCBI-generated; 18 of the 23 came from a
single submitter, and 21 of 23 were Tanzanian. No assembly was excluded on
length, N50, GC content or ambiguous bases, and the highest contig count
among retained assemblies is 500.

We note separately that Kleborate's own `QC_warnings` field flags 193
assemblies for ambiguous bases, and that this flag too is absent from all
1,617 NCBI-generated assemblies and present in 193 of 1,019
submitter-deposited ones. We did not use it as an exclusion criterion. It
is reported here because it is a second, larger instance of the pattern
documented in Result 13, and because an analyst who did adopt it as a
filter would remove eight times as many genomes, again none of them
NCBI-generated.

## Study classification

The 85 contributing BioProjects were consolidated into 65 study groups,
where a study group is the unit of sampling: a single collection effort
with one sampling frame, which may span more than one BioProject or
occupy part of one.

Each study group was classified on three axes by reading the associated
publication where one existed, and otherwise the BioProject description
and BioSample metadata:

- **Design** — sepsis cohort, carriage survey, clinical collection,
 routine surveillance, outbreak or transmission investigation,
 environmental, one health, capacity building, methods development,
 comparative genomics, case report, or unknown.
- **Selection** — whether isolates were chosen on a phenotypic or
 resistance criterion before sequencing: unselected, ESBL-selected,
 MDR-selected, carbapenem-selected, ESBL and carbapenemase-selected,
 or unclear. Throughout, *unselected* means unselected with respect to
 resistance within the study's own sampling frame. It does not mean
 representative of any wider population: a collection of bloodstream
 isolates from one referral hospital is unselected in this sense even
 though referral and admission have already selected the patients. The
 term constrains only the step between isolate collection and
 sequencing.
- **Setting** — the sampling frame as stated.

Each classification carries a confidence level and a flag recording the
evidence available (`methods_verified_published`,
`publication_match_uncertain`, `no_publication_found_searched`,
`no_stated_selection`, `CONFLICTING_PUBLICATIONS`, and others). Selection
was verified against published methods for 1,963 genomes (55.9%); for
805 genomes (23%) provenance could not be determined from the public
record at all. The full classification, with evidence for each study
group, is provided as a supplementary table.

Where one publication deposits to more than one accession, the
accessions are treated as one study group rather than as independent
contributions. This applies to the two Kenyan carbapenem accessions
PRJNA555206 and PRJNA636771, both named in the data-availability
statement of the same paper (10.1371/journal.pone.0246937); they were
merged into a single group, reducing the group count from 65 to 64. We
checked for overlapping isolates before merging: the two accessions
share no BioSample identifier, and only one of them (PRJNA636771)
contributes an assembly to the corpus at all, so no genome was counted
twice under either the merged or the unmerged treatment.

## Retrieval strategies

- **S1** ENA country-field query alone (n = 1,587) — the conventional
 single-archive approach, used as the reference.
- **S2** NCBI Pathogen Detection alone (n = 1,049).
- **S3** union of S1 and S2, deduplicated on BioSample (n = 2,636).
- **S4** accessions harvested from the methods and data-availability
 sections of the source publications. Specified in advance and not
 executed as a retrieval: its ceiling is determined by how many study
 groups have an identifiable source publication at all, which is 40 of
 64, holding 2,090 genomes. We report that bound (n ≤ 2,090) rather
 than the harvested corpus, and used the publications instead to audit
 the study-group classification (see Results).
- **S5** S3 restricted to assemblies passing quality control, defined as
 500 contigs or fewer (n = 2,613).
- **S6** S3 extended to records whose submitted species name falls
 outside the complex, genotyped to establish true membership.
- **S7** S3 restricted to *K. pneumoniae sensu stricto* (n = 2,363).
- **S8** S3 restricted to records with collection date, host and
 isolation source all populated (n = 2,146).

## Statistical analysis

Proportions are reported with exact binomial (Clopper–Pearson) 95%
confidence intervals [@clopper1934]. Two-group comparisons of binary outcomes used
Fisher's exact test; comparisons across more than two groups used the
chi-square test of independence. Association between the design and
selection classifications was quantified with Cramér's V.

Three analyses addressed the dependence of estimates on study
composition. **Leave-one-study-out** recomputed the rank ordering of
sequence types with each study group removed in turn. **Study-level
rarefaction** resampled study groups without replacement over 200
permutations to characterise how sequence-type richness accumulates with
contributing studies rather than with genomes. **Country-pair
decomposition** examined, for each pair of countries, whether any study
sampled both, and the clonality of each arm.

Convergence of resistance and virulence was computed under three
published definitions on a shared denominator, with numerators reported
for each: D1, ESBL or carbapenemase plus any of *ybt*, *clb*, *iuc* or
*rmpADC*; D2, ESBL or carbapenemase plus *iuc* or *rmpADC*; D3,
carbapenemase plus *iuc* or *rmpADC*.

Analyses were performed in Python 3.11.18 with pandas, NumPy
[@harris2020array], SciPy [@virtanen2020scipy] and matplotlib
[@hunter2007matplotlib].

## Reproducibility

All retrieval scripts, classification tables, analysis code and figure
code are available at
https://github.com/ogotidancanmogire-ux/kpsc-ascertainment. The
computational environment is pinned in `environment.yml`. Assemblies,
raw reads and the Pathogen Detection metadata release are not
redistributed; every script that produced a table or figure in this
manuscript is committed, and each figure can be regenerated from the
master genotype table.

Because the archives grow, reproducing this analysis exactly requires
the stated Pathogen Detection release and retrieval dates. Re-running
the retrieval today returns a different corpus.
