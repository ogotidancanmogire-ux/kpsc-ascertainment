# Discussion

*Draft, 27 December 2026. Roughly 1,650 words. References inserted 27
December 2026; every DOI resolved and checked against the record it
points to. Papers marked " " were cited from their
abstract alone and the claim attached to each is an existence claim, not
a number or a finding. The subsection "What this analysis got wrong" is
optional — see the note at the end of this file.*

## Principal findings

Public genomic data from East Africa does not support the regional
claims most commonly drawn from it. No dominant *Klebsiella pneumoniae*
species complex lineage is identifiable: the three leading sequence
types are separated by three genomes, and which one leads depends on
the archive queried and on which individual studies are included.
Resistance prevalence varies 114-fold across isolate-selection strata
and three orders of magnitude across competing definitions of
convergence applied to the same genomes — a quantity for which no
canonical definition exists, the candidate markers having been described
across a literature that treats virulence and resistance as separate
problems [@russo2019hypervirulent; @lam2018population;
@wyres2019distinct; @lam2018genetic]. Study design and isolate
selection are so strongly associated that the carriage-versus-invasive
contrast cannot be measured at all. And the quality filters an analyst
would reach for to improve such a corpus act on studies rather than
records, in ways structured by country. None of this is visible in
single-centre or single-programme studies, where the sampling frame is
known to the investigators [@musicha2017trends; @gorrie2022genomic].

Underneath all of these sits a finding about the record itself. We
classified every study group by sampling design and isolate selection
criterion, as any reanalyst must. For 71% of the genomes we were able to
read the source publication; for a further 17% we classified from the
BioProject description alone; and for 12% we identified no source to
read. Where we did read, the archive record had been wrong about 2 of 17
study groups, 10.4% of those genomes. Those 17 were the groups whose
classification carried the most weight rather than a random sample, so
the figure is not an unbiased error rate. But it means that among the
classifications on which our own headline numbers depended, roughly one
in nine was wrong, and none of the errors was visible in any archive
field.

That public pathogen genome collections are selected rather than
sampled is not a new observation; that pathogen genome collections
carry the imprint of how and why they were assembled has been noted
across genomic epidemiology [@didelot2012transforming;
@grad2014epidemiologic; @baker2018genomic; @hendriksen2019using]. In the
closest prior treatment we found, resistance trends in *Escherichia coli* from food animals were
inferred from 7,632 public genomes and the authors screened each
genome's BioProject metadata — consulting the associated publication
where the metadata were insufficient — to code whether the originating
study had selected on resistance, on virulence or on particular strains;
4,771 of 7,632 genomes were classed as not selected, and any genome
unknown on any criterion was conservatively assigned to the selected
group [@pires2022ecoli]. They
found trends robust to that distinction, with a mean absolute difference
in resistance estimates of 3.16% between the full and non-selected sets.
Our finding differs in magnitude rather than in kind, and the difference
is instructive: for carbapenemase in this organism and region the
selection gradient spans 114-fold, not 3%. We also depart from that
study in keeping records of unknown selection status as their own
stratum rather than folding them into the selected group, because 23% of
this corpus falls there and the assumption made about it drives the
result.

None of this reflects error by the depositing groups. The archives are
behaving as designed, and the studies are internally sound. The problem
arises only when records assembled under incompatible sampling frames
are pooled into a regional estimate, which is what a retrieval query
does by default.

## The estimand problem

Pooling public genomes into regional prevalence estimates is now routine
and increasingly automated. The genotyping framework used here was
itself introduced alongside an application to publicly available
*Klebsiella* genomes, presented as an illustration of what systematic
genomic surveillance could deliver
[@lam2021kleborate], and the AMRnet platform now computes pooled national
annual prevalence from exactly such data and presents it to a
policy-facing audience
[@cerdeira2026amrnet]. Its
*K. pneumoniae* dashboard is populated from all public *K. pneumoniae*
genomes in Pathogenwatch [@argimn2021rapid]; the authors state that purpose-of-sampling
exclusions are currently applied for *Salmonella* Typhi and
*Neisseria gonorrhoeae* only. Such reports typically describe their
corpus by its size and its geographic span. Our results suggest neither
quantity determines what the estimate means.

The effective sample size for a regional estimate is the number of
contributing studies, not the number of genomes: the confidence interval
on ESBL prevalence narrows with studies and the sequence-type
accumulation curve is still rising at 53 of them. A corpus of 2,636
genomes from 53 studies behaves, for these purposes, far more like 53
observations than like 2,636.

More fundamentally, the quantity being estimated is not well defined.
"Carbapenemase prevalence in East African *Klebsiella*" has no single
value in these data, because every genome's probability of inclusion
depends on decisions made before sequencing — whether the originating
study screened on resistance, which archive it deposited to, whether it
deposited assemblies or reads. Those probabilities are unknown and
unknowable from the record. A prevalence computed over such a corpus is
a weighted average whose weights are set by deposition behaviour.

A reader may reasonably ask what the corpus should be compared against.
Culture-based surveillance has been reported from every country in this
region — clinical and carriage isolates from Kenya
[@muraya2022antimicrobial; @taitt2017antimicrobial], Tanzania
[@sonda2018molecular; @msanga2026epidemiology], Uganda
[@mboowa2021transmission; @sserwadda2023unraveling;
@namusoosa2024epidemiology] and Ethiopia
[@legese2022sepsis; @kitaba2024antimicrobial], alongside regional
syntheses [@gahimbare2024antimicrobial; @aruhomukama2023investigating;
@kakooza2023antimicrobial] and work situating human isolates in a wider
agricultural context [@mdegela2021antimicrobial]. These are not a
benchmark against which our figures can be scored. They differ among
themselves in specimen type, patient population, case definition and
susceptibility-testing method, and most sequenced no isolates at all, so
a discrepancy between a phenotypic prevalence reported there and a
genotypic prevalence computed here is uninterpretable in either
direction. What they do establish is that the region is not
under-studied in the sense of having no data. It is under-represented in
the sense that the studies which exist largely did not deposit genomes,
and those that did deposited them for reasons of their own. The gap this
paper describes is therefore not an absence of East African *Klebsiella*
research; it is a mismatch between the research that exists and the
subset of it that a public-archive query returns.

*Drafting note: none of the comparator studies cited in this paragraph
has been read in full. The paragraph deliberately attributes no
numerical finding to any of them. If you later want to quote a
prevalence from one, read that paper first and add it to the
reference-placement record.*

## Why better reporting is not sufficient

The obvious remedy is fuller metadata: report the sampling frame, state
the selection criterion, use controlled vocabularies — the
Genomic Standards Consortium's MIxS checklists and environmental
packages were built for this purpose
[@yilmaz2011mixs; @eloefadrosh2024mixs], and the cost of ignoring them
has been argued elsewhere [@schriml2020covid].
These are worth doing, and our reporting checklist is offered in that
spirit. But two of our results suggest reporting alone would not
resolve the problem, for reasons that concern identifiability rather
than the quality of any investigator's reporting.

First, design and selection are not separable in the deposited corpus.
No carriage survey deposited unscreened isolates and essentially no
sepsis cohort deposited screened ones, so even perfectly reported
metadata would leave the contrast unidentifiable. Identifiability is a
property of what was deposited, not of how it was described.

Second, conditioning on everything the record discloses leaves the
disagreement intact. Among five unscreened sepsis cohorts — all
cohorts of living patients with clinically suspected sepsis, all
depositing unscreened isolates — ESBL prevalence ranges from 48.3% to
92.2%. We cannot say what drives that range.
Unmeasured study-level factors, genuine epidemiological differences
between these settings, or both are compatible with the data. But
whatever the cause, it is not something fuller reporting of design and
selection would have captured, because both were already held fixed
across these five.

A third observation belongs here as a recommendation rather than as
evidence, and it points at our own procedure rather than at anyone
else's reporting. Where we misclassified study groups, the published
methods stated the sampling frame plainly. The original investigators
reported what they did; the fault was in our classification, whose
categories were not fine-grained enough to separate post-mortem
mortality surveillance from cohorts of living patients, or a single
resistance screen from a double one. That is a limitation of the
approach taken here, and the first recommendation we draw from it is
for ourselves and for anyone reusing these data: design and selection
should be read from the methods, not inferred from the archive record,
wherever a source publication exists.

The recommendation that follows for infrastructure is correspondingly
narrow. An archive record is a snapshot taken at deposit and is not
revised when the methods paper appears, so a reanalyst working from
archive fields alone inherits whatever the record did not carry. The
remedy is not a heavier deposit burden on depositors, who in these
cases had already published the relevant detail, but a durable link
from a deposit to its publication, and a controlled vocabulary for
design and selection with enough resolution to record the distinctions
that mattered here. We offer our categories as a starting point and not
as an adequate scheme; their inadequacy is one of this study's
findings.

Arriving at those five required a correction that makes the point more
sharply than the result does. A sixth collection, which we had
classified as a sepsis cohort and which carried the highest ESBL
prevalence of the six, turned out on reading its methods to be
post-mortem mortality surveillance: every isolate came from a child who
died. Sampling on death is sampling on severity, and it does not belong
beside cohorts of living patients. The source publication said so
plainly. What hid it was not a gap in the record but our own controlled
vocabulary, in which a single `sepsis_cohort` category was wide enough
to hold two incompatible sampling frames.

This sharpens the argument rather than weakening it. The remedy usually
proposed for ascertainment problems is richer structured metadata drawn
from controlled vocabularies. But a vocabulary is a set of categories
chosen in advance, and any such set will be too coarse somewhere. Ours
was. The information that would have prevented the error existed only
in free-text methods, which no retrieval query reads and no archive
field captures.

## Filters are sampling decisions

The three filters we examined — assembly availability, metadata
completeness and quality control — are each presented in the literature
as neutral quality criteria. Each is in fact a sampling decision, and
each operates at the level of the study.

The clearest case is quality control. Because Pathogen Detection
assembles the reads it ingests, 61.3% of the genomes in this corpus were
assembled centrally by NCBI rather than by the depositing group, and the
proportion ranges from 95.6% of Ethiopian genomes to 3.4% of Ugandan
ones. Centrally generated assemblies are more contiguous and, in this
corpus, none of 1,617 failed quality control, while 23 of 1,019
submitter assemblies did. A quality threshold applied here therefore
cannot remove a centrally assembled genome. It can only remove a
submitter-assembled one — and because assembly route is
country-structured, applying one removes Ugandan and Tanzanian genomes
preferentially.

Reassuringly, assembly route does not affect what the retained genomes
are found to carry: capsule and O-locus typeability and sequence-type
assignability are indistinguishable between the two. The effect is on
corpus composition rather than on genotype calls. But composition is
precisely what a regional estimate is made of.

This has a specific implication for low- and middle-income settings.
Programmes that built sequencing capacity across the continent report
that procurement delays, short funding cycles, staff turnover and
limited bioinformatics autonomy persist as structural constraints
[@afroscreen2026; @mboowa2024pathogen; @tegally2022evolving], and the SeqAfrica network — which generated part of
the Tanzanian contribution to this corpus — lists metadata completeness
among the challenges carried into its second phase
[@nilsson2025seqafrica]. Groups with
less sequencing infrastructure are more likely to deposit reads without
assemblies, and more likely to deposit assemblies that a quality
threshold rejects. Filters that look technical therefore remove
contributions from exactly the settings a regional analysis most needs
to represent.

## An asymmetry worth stating

Every criticism in this paper applies only to groups that deposited
their data publicly. Studies that sequenced isolates and deposited
nothing are invisible to this analysis and to every analysis like it.
The groups whose sampling frames we were able to scrutinise are those
who made scrutiny possible. Any reading of this work as a criticism of
those groups inverts its argument.

## What this analysis got wrong

During this analysis our own pipeline produced four plausible,
internally consistent and wrong results. These are distinct from the
four reclassifications reported in the Results, which concern how we
classified published studies; the errors below are faults in our own
code and intermediate data, found and corrected before any result was
finalised. A metadata-completeness check
reported 100% because the null marker in that field was not one we had
tested for. A misannotation rate pooled two samples, one of which had
been selected on the outcome being measured. A join between archives
silently matched nothing because one writes assembly accessions with a
version suffix and the other does not. A figure plotted one definition
of convergence beneath a caption describing three, because the two wider
definitions had never been stored as columns. In each case the totals
reconciled and nothing in the output looked wrong.

We report these because they are the same failure mode the paper
documents. Public archives return answers that appear settled because
nothing in the record contradicts them, and an analyst working carefully
with the data in front of them can reproduce that failure repeatedly in
a single day. We have no reason to think our pipeline is unusually
error-prone; we think the errors were visible only because the study was
designed to look for exactly this.

## Limitations

All genomic results are computed on the 2,636 records carrying a
deposited assembly. The 874 deposited as reads only have not been
assembled, and their effect on every estimate here is unresolved; we
report assembly availability separately rather than treating it as a
neutral filter. [Insert subset-test result and what it does and does not
establish.]

Our study-group classification rests on published methods for 55.9% of
genomes; for 23% provenance could not be determined from the public
record at all. Those undeterminable records are disproportionately
surveillance-programme deposits, which a reanalyst would be most likely
to treat as unselected — the assumption our data suggest is least safe.

The corpus covers five countries with any deposited genomes, of which
one contributes three. Conclusions about between-country structure in
the region therefore rest on four countries, and we show that no pair of
them supports a valid contrast.

Finally, the archives grow. Our figures describe a corpus retrieved on
24–25 November 2026 from a stated Pathogen Detection release. A
retrieval performed today would return a different corpus, which is
itself among the findings.

## Implications

For analysts: report the retrieval strategy as a methodological choice
with consequences, not as a preliminary step; report the number of
contributing studies alongside the number of genomes; and treat quality
filters as sampling decisions requiring justification. Where a corpus is
assembled from reads rather than from submitted assemblies, two further
checks are warranted before analysis, because neither sequencing platform
nor sequencing depth is selected on by a taxon-and-country archive query:
confirm the read length of each run, since a long-read deposit will satisfy
every retrieval criterion and then fail assembly; and confirm coverage, since
a run too shallow to assemble is indistinguishable in the record from one
that is not. Record the cause of each assembly failure rather than its
occurrence alone. A failure message reports that no contigs were produced;
it does not report whether this was a property of the deposited data or of
the environment the analysis ran in, and the two have opposite implications
for what the resulting corpus represents.

For depositors: the single most valuable addition to a deposit is a
machine-readable statement of the isolate selection criterion. Our data
suggest this matters more than any other metadata field, because it
moves prevalence estimates by more than an order of magnitude.

For archives: species assignment, assembly provenance and selection
criteria are currently either submitter-supplied without revision,
recorded only in a lineage field, or absent. Two of the three changes we
would argue for are already on a published roadmap: the AMRnet authors
state an intention to curate purpose-of-sampling information so that
genome sets unsuitable for prevalence estimation can be excluded, and to
report the number of independent sources contributing to each summary
statistic alongside the raw genome count
[@cerdeira2026amrnet]. Our
results quantify why both matter — the first moves carbapenemase
prevalence 114-fold, and the second is the quantity that actually sets
the width of a regional confidence interval. We would add assembly
provenance as a third, on the evidence of Result 13. A fourth is narrower
but cheap, and concerns file naming rather than fields. The `library_layout`
declaration was wrong for 3 of the 54 runs we retrieved at read level, which
is a small rate. But a single-file run brokered through SRA is served with a
`_1` suffix where an ENA-native single-file run carries none, so a reanalyst
who infers pairing from filenames fails on deposits whose metadata is entirely
correct. Consistent file naming, or an explicit per-run file manifest, would
remove a failure mode that no amount of care with the metadata fields can
reach.

One recommendation here is for analysts rather than archives, and it is the
cheapest in this paper. Every long-read run we lost carries
`instrument_platform = OXFORD_NANOPORE` in a structured field that the ENA
portal returns on request. Nothing was hidden; our query simply did not ask.
A retrieval that requests sequencing platform alongside taxon and country can
exclude those runs, or route them to an assembler that suits them, before a
single byte is transferred. That this did not occur to us until the assembler
failed is itself evidence for the paper's central claim: the retrieval query
is a methodological choice, it is usually made once and never revisited, and
its consequences surface far downstream of where it was made.

For the field: a regional estimate drawn from public genomes should
state what it is an estimate of. On present evidence, for this region
and this organism, it is an estimate of deposition behaviour.
