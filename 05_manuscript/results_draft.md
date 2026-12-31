# Results

*Draft, 27 December 2026. Thirteen results in six subsections, ordered
so each depends only on what precedes it. Figure callouts match the
current numbering. Square brackets mark values to confirm.*

## The corpus

Retrieval returned 3,510 deduplicated BioSamples from five East African
countries, of which 2,636 (75.1%) carried a deposited assembly and were
genotyped (Figure 1). These came from 85 BioProjects consolidated into
64 study groups, of which 53 contributed at least one assembly; the
remaining twelve deposited reads only and are therefore absent from
every analysis below.

Sampling is heavily concentrated. Kenya contributes 1,355 of the 2,636
analysed genomes and Rwanda contributes three, although Rwanda has 30
deposited records — the difference is assembly availability, to which we
return. Within each country, the largest two study groups supply between
47.7% (Kenya) and 80.3% (Ethiopia) of that country's genomes
(Figure 5c).

Metadata completeness, counting a field as populated only where it holds
a usable value rather than a null marker, averages 97.6% for collection
date, 85.5% for host and 79.0% for isolation source across study groups,
with groups at 0% on each. Completeness measured this way still
overstates usability: `collection_date` is present for every genome but
resolves to a full date for only 1,805 of 2,636, with 587 carrying a
year alone and 180 given as ranges; and `isolation_source` holds 57
distinct free-text strings for approximately eight real categories,
including both `blood` (547) and `Human blood sample` (168), and both
`stool` (371) and `feces` (178).

## No dominant lineage is identifiable

Across the union corpus the three most frequent sequence types are ST17
(156 genomes, 5.92%, 95% CI 5.05–6.89), ST39 (153, 5.80%, 4.94–6.77) and
ST147 (145, 5.50%, 4.66–6.44). Three genomes separate first place from
second and eleven separate first from third; the intervals overlap
almost entirely.

Rank order is not stable under either of the two perturbations we
applied. Across archives, ENA alone returns ST39, ST147, ST1741, ST17
and ST397 as its five most frequent lineages, while Pathogen Detection
alone returns ST17, ST307, ST39, ST3296 and ST14 — two of five are
shared (Figure 2b). Under leave-one-study-out over the full corpus,
three different sequence types take first place across 54 leave-outs
(Figure 4b): the identity of the region's leading lineage is determined
by which laboratories happened to deposit. Lineages reported as locally
dominant elsewhere in sub-Saharan Africa, such as ST307 in South Africa
[@lowe2019klebsiella], are not recoverable as such from a corpus
assembled this way.

Study-level rarefaction shows why. Sequence-type richness accumulates
with contributing study groups rather than with genomes, and the curve
is still climbing at 53 studies (Figure 4c). The effective sample size
for these estimates is the number of studies, not the number of genomes:
the 95% interval on ESBL prevalence is 32.99 percentage points wide at
ten contributing studies, 20.17 at twenty and 10.27 at thirty.

## Prevalence estimates depend on selection, not epidemiology

Carbapenemase prevalence ranges 114-fold across non-zero selection strata,
and 47-fold between unselected and carbapenem-selected, the two strata that
bracket the question most directly (Figure 3a): 0.78% among ESBL-selected (n = 384,
CI 0.16–2.27), 1.89% among unselected (n = 1,163, 1.19–2.85), 9.54%
among MDR-selected (n = 975, 7.77–11.56) and 88.9% among
carbapenem-selected (n = 18, 65.29–98.62). The two largest and most
precisely estimated strata, unselected and MDR-selected, differ 5-fold.
Two further strata contain a single genome each and are excluded from
these comparisons.

The upper stratum requires a caveat we state here rather than leave to
a reader, and it involves two distinct uncertainties that should not be
conflated. The first is sampling error in the resistance estimate: the
stratum comprises eighteen genomes, so its interval spans 65.3% to
98.6%. The second is uncertainty in the selection classification
itself, which no interval here captures. Of those eighteen genomes, one
has a source publication we were able to read, nine come from a deposit
with no publication at all, and the remainder are classified from
BioProject titles; the possibility that some are not in fact
carbapenem-selected is therefore real and unquantified. The confidence
interval is conditional on the classification being correct and says
nothing about whether it is. The direction of the gradient is not in
doubt. Its magnitude rests on a classification we were able to verify
against published methods for one genome in eighteen, and the 114-fold
figure should be read as an upper bound on the true spread rather than
as an estimate of it. Across archives the same quantity moves less but still moves:
ESBL carriage is 88.09% under S1 and 79.31% under S2, and aerobactin
0.50% against 1.62% — a 3.2-fold difference in the marker that defines
hypervirulence.

Convergence of resistance and virulence spans three orders of magnitude
across three published definitions applied to the same 2,636 genomes
(Figure 5a): 1,159 genomes (43.97%) under D1, 10 (0.38%) under D2 and 2
(0.08%) under D3. The step from D1 to D2 is 116-fold and arises entirely
from whether yersiniabactin counts, a determinant carried by 1,244
genomes (47.19%) and not a hypervirulence marker on its own. Component
prevalences on the same denominator are ESBL 2,230 (84.60%),
carbapenemase 141 (5.35%), *clb* 5 (0.19%), *iuc* 25 (0.95%) and
*rmpADC* 19 (0.72%).

## Study design and isolate selection cannot be separated

Design and selection are strongly associated in this corpus (Cramér's
V = 0.637; χ² = 10,683, df = 150). Two quantities move in opposite
directions under the reclassifications described in Methods and should
be reported separately. The overall association weakens slightly:
Cramér's V falls from 0.661 to 0.637, because moving one collection out
of the sepsis-cohort category and another out of carriage-survey makes
the design-by-selection table marginally less concentrated. The
sepsis-specific finding strengthens: the proportion of sepsis-cohort
genomes drawn from unscreened collections rises from 82.3% to 99.3%,
because the collection removed was the only sepsis cohort contributing
screened isolates. Neither movement changes the qualitative conclusion;
only the second is a strengthening, and it concerns the sepsis category
alone. 94.2% of carriage-survey genomes come
from ESBL-screened collections and 99.3% of sepsis-cohort genomes from
unscreened ones (Figure 3c). A comparison of ESBL carriage between the
two designs gives an odds ratio of 0.14 (p = 6.3 × 10⁻¹⁷), but that
difference cannot be attributed to design rather than to screening,
because no carriage survey deposited unscreened isolates and
essentially no sepsis cohort deposited screened ones. This is a limit on
what these data can measure. It is not evidence that carriage and
invasive isolates do not differ biologically — a question this corpus
cannot address in either direction.

Conditioning on both axes does not resolve the disagreement between
studies. Within the five unscreened sepsis cohorts — all cohorts of
living patients with clinically suspected sepsis, all depositing
unscreened isolates, n = 722, and including two multi-country neonatal
sepsis studies [@sands2021barnards; @boceska2024assessment] — ESBL prevalence ranges from 48.3%
(CI 39.0–57.7) to 92.2% (87.4–95.6) (χ² = 95.8, df = 4,
p = 7.7 × 10⁻²⁰; Figure 4a). The pooled estimate describes none of the
five. Design and selection as recorded therefore do not account for the
spread; what does account for it is not established here, and
unmeasured study-level factors, genuine epidemiological differences
between settings, or both remain compatible with these data.

Arriving at that comparison required a correction worth reporting. A
sixth collection initially classified as a sepsis cohort is in fact
post-mortem mortality surveillance, sampling only children who died,
and it carried the highest ESBL prevalence of the original six at
92.7%. Sampling on death is sampling on severity. The difference was
stated plainly in the source publication; what obscured it was our own
design vocabulary, in which one `sepsis_cohort` category admitted two
incompatible sampling frames.

No between-country comparison is identifiable either. Of ten country
pairs, eight have no study sampling both. Tanzania–Uganda has arms of
five and four genomes. Ethiopia–Tanzania rests on a single study that is
clonal at both sites (78% ST1741 in Tanzania, 77% ST3296 in Ethiopia),
and Kenya–Uganda rests mainly on an MDR-selected global collection.

## Quality filters act on studies, not records

Three filters routinely presented as quality criteria each operate at
the level of the study rather than the record.

**Assembly availability** varies from 91.7% in Kenya to 10.0% in Rwanda.
The 874 read-only records are not a random slice: they comprise 1,006
runs concentrated in Ethiopian sepsis cohorts (299) and Tanzanian
carriage surveys (252), and 80 of the 86 environmental runs are Ugandan.

**Metadata completeness** removes 19% of genomes but 30% of study
groups.

**Quality control** cannot act neutrally because the corpus contains two
kinds of object. Pathogen Detection assembles the reads it ingests, so
1,617 of 2,636 assemblies (61.3%) were generated centrally by NCBI
rather than by the depositing group, and the proportion is
country-structured: 95.6% of Ethiopian genomes against 3.4% of Ugandan.
The two routes do not produce equivalent output — NCBI assemblies carry
1.53 times the N50 and a third fewer contigs — and none of the 1,617
failed quality control while 23 of 1,019 submitter assemblies did
(Fisher's exact p = 2.8 × 10⁻¹⁰; submitter failure rate 2.26%, CI
1.44–3.37). A quality threshold applied to these data therefore cannot
remove an NCBI-assembled genome; it can only remove a
submitter-assembled one, and so acts selectively on Uganda and Tanzania.
Genotyping is unaffected: K locus typeability is 98.3% in both groups, O
locus 99.6% against 99.5%, and unassignable sequence types 5.38% against
5.99%. The effect therefore governs which genomes a filter retains, not
what the retained genomes are found to carry.

## Provenance and species identity in the public record

Provenance could not be determined for 805 genomes (23%), which sit in
study groups for which no publication citing the queried accessions was
identified using the search strategy documented in Methods, or for
which the candidate publications were contradictory or could not be
matched to the deposit. We report the outcome of a defined search, not
the non-existence of a source paper; a publication that does not cite
its own accessions in indexed full text is invisible to this strategy
and may well exist. These are disproportionately
surveillance-programme and capacity-building deposits — precisely the
records a reanalyst would default to treating as unselected.

Species identity is also archive-dependent. ENA holds 180 East African
*Klebsiella* records whose submitted species name falls outside the
complex, 120 of them *K. oxytoca*. Of the 116 that carry a deposited
assembly and could therefore be genotyped, 48 are genuine complex
members, 45 are genuinely outside it and 23 cannot be assigned a species
by Kleborate at all; the remaining 64 have no assembly in either archive
and cannot be checked by anyone (Figure 6). An ENA query filtered on the
submitted species name — the conventional approach, and this study's S1
— discards all 48. The union with Pathogen Detection recovers 46 of
them, because NCBI assigns taxonomy by average nucleotide identity
rather than accepting the submitted string. Among records that no
archive had already corrected, the misannotation rate is 2 of 70 (2.9%,
CI 0.3–9.9), so the 64 uncheckable records are expected to contain
approximately two further complex members.

## What the classification rests on, and how often it is wrong

Classifying a study group by design and selection criterion requires a
source. For the 64 groups in this corpus the source differs, and we
record which applies to every row, and the assignment is derived in a
single script (`make_supplementary.py`) so that the manuscript and
Supplementary Table S1 cannot drift apart. For 17 groups and 1,870
genomes (70.9%) we read the published methods in full. For 43 groups and
461 genomes (17.5%) we read no methods and classified from the
BioProject description alone. For 4 groups and 305 genomes (11.6%) the isolate-selection criterion
could not be verified from the public records examined using the search
strategy documented above: no paper citing the accessions was identified
in Europe PMC's indexed full text, and neither archive publishes a
submitter contact. We state this as the outcome of that search rather
than as evidence that no source paper exists. Author enquiries were
considered and discontinued, since no contact address is published for
these deposits and no corresponding author was identified.

Reading the methods changed the classification more often than we
expected. Of the 17 groups whose publications we read in full, 2 had
been misclassified from the archive record: a four-hospital Ethiopian
sepsis collection recorded as ESBL and carbapenemase-selected, whose
publication states that all 301 Enterobacteriaceae isolated from 1,416
patients were sequenced; and a Ugandan collection recorded as an
ESBL-selected carriage survey, which is in fact a One Health collection
under a double screen, ESBL-positive and then cefepime-resistant. That
is 2 of 17 groups and 195 of 1,870 genomes, 10.4%. Neither error was
visible in any archive field, and the two ran in opposite directions:
one made the corpus appear more selected than it was, the other less.

This rate must be read with its own selection in mind. The 17 groups we
read were not drawn at random. They were chosen because they carried the
most weight — the largest contributors to each stratum, and the groups
whose misclassification would move a published figure. The error rate
among the groups most worth checking is therefore not an unbiased
estimate of the error rate across all 64, and we do not offer it as one.
What it establishes is narrower and still substantial: among the
classifications that mattered most, roughly one in nine was wrong, and
every one of them was wrong in a way no archive field disclosed.

## A literature-first retrieval is the most incomplete of all

S4 was specified as a retrieval strategy in which the corpus is
assembled from the accession lists given in each source publication,
rather than by querying an archive. We did not execute it, because its
ceiling can be established without doing so and that ceiling is
decisive.

A literature-first retrieval can only reach genomes whose study group
has an identifiable source publication. Forty of the 64 study groups
do. Those groups hold 2,090 of the 2,636 genomes, so S4 recovers at most
**79.3%** of the deposited corpus, and 546 genomes (20.7%) are
unreachable by construction. This is an upper bound in a second sense
too: it assumes every publication lists every accession it deposited,
which the data-availability sections we read frequently did not.

The comparison across strategies is therefore: S2 (Pathogen Detection
alone) 1,049; S1 (ENA alone) 1,587; S4 (literature-first) at most 2,090;
S8 (metadata-complete) 2,146; S7 (*sensu stricto*) 2,363; S5
(QC-filtered) 2,613; S3 (union) 2,636.

The ordering is the finding. The strategy that reads the methods — the
most careful one available, and the one this paper's recommendations
point toward — retrieves less of the corpus than almost any archive
query, and the two largest study groups in the dataset, holding 424
genomes between them, are invisible to it entirely. Rigour and coverage
pull in opposite directions here, and an analyst who follows the
published record where it exists is left describing a different and
smaller population than one who takes whatever the archive returns.

## Feasibility of read-level retrieval

874 records in this corpus carry reads but no deposited assembly, and are
therefore absent from every result above. Whether they are recoverable is a
question about infrastructure rather than about the archive, and it is
answerable only by attempting it. We drew 54 runs across the sampling designs
and countries represented in the corpus and attempted retrieval and assembly
for each, under a fixed wall-clock budget rather than to completion, so that
runs not reached within the budget are recorded explicitly rather than left
implicit in what is missing.

Retrieval is largely feasible. Fifty-three of the 54 runs transferred, approximately 19 GB, over about
fourteen hours on a domestic connection in Kericho, Kenya that dropped
repeatedly; what this required was a resumable client and an overnight window
rather than more bandwidth. We report this because the opposite assumption —
that read-level reuse is closed to settings like ours — is easy to make and
wrong.

Retrieval is also slow and uneven, and the unevenness is the more useful
finding. Per-run transfer rates measured over whole transfers spanned
74 kB/s to 1.12 MB/s within a single evening, a fifteen-fold range on one
connection, against 4.9 MB/s for assembly downloads over the same link. One
1.3 GB run later stalled at 1–4 kB/s and did not complete within the budget at
all. A planning figure drawn from any single measurement would therefore be
wrong by an order of magnitude in one direction or the other, and we report the
variance rather than a rate.

Transfer completing is not the same as data arriving intact. Six of the 54
transfers completed to the download client's satisfaction and produced
unreadable gzip, which surfaced later as assembly failures and would have been
attributed to the deposited data had the files not been tested. Integrity
checking before assembly is therefore not optional in a reuse pipeline, and its
absence converts a transfer fault into an apparent property of the archive.

Of the 53 runs that transferred, 48 assembled (90.6%), including three assembled from single-end data. Five could not be assembled, and the
reasons are the subject of the next subsection. Counting the run that never transferred, 6 of the 54 runs selected (11.1%) did not reach a successful assembly. Outcomes are reported per run and per stratum in Supplementary Table S2; we claim nothing about the remaining
820 read-only records beyond what these 54 show.
