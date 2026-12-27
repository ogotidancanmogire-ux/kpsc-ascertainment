# Discussion

*Draft, 27 December 2026. Roughly 1,650 words. References inserted 27
December 2026; every DOI resolved and checked against the record it
points to. Papers marked "(not read in full)" were cited from their
abstract alone and the claim attached to each is an existence claim, not
a number or a finding. The subsection "What this analysis got wrong" is
optional — see the note at the end of this file.*

## Principal findings

Public genomic data from East Africa does not support the regional
claims most commonly drawn from it. No dominant *Klebsiella pneumoniae*
species complex lineage is identifiable: the three leading sequence
types are separated by three genomes, and which one leads depends on
the archive queried and on which individual studies are included.
Resistance prevalence varies 147-fold across isolate-selection strata
and three orders of magnitude across competing definitions of
convergence applied to the same genomes. Study design and isolate
selection are so strongly associated that the carriage-versus-invasive
contrast cannot be measured at all. And the quality filters an analyst
would reach for to improve such a corpus act on studies rather than
records, in ways structured by country.

That public pathogen genome collections are selected rather than
sampled is not a new observation. In the closest prior treatment we
found, resistance trends in *Escherichia coli* from food animals were
inferred from 7,632 public genomes and the authors screened each
genome's BioProject metadata — consulting the associated publication
where the metadata were insufficient — to code whether the originating
study had selected on resistance, on virulence or on particular strains;
4,771 of 7,632 genomes were classed as not selected, and any genome
unknown on any criterion was conservatively assigned to the selected
group ([Pires et al. 2021](https://doi.org/10.1093/jac/dkab451)). They
found trends robust to that distinction, with a mean absolute difference
in resistance estimates of 3.16% between the full and non-selected sets.
Our finding differs in magnitude rather than in kind, and the difference
is instructive: for carbapenemase in this organism and region the
selection gradient spans 147-fold, not 3%. We also depart from that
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
([Lam et al. 2021](https://doi.org/10.1038/s41467-021-24448-3))
(not read in full), and the AMRnet platform now computes pooled national
annual prevalence from exactly such data and presents it to a
policy-facing audience
([Cerdeira et al. 2026](https://doi.org/10.1093/nar/gkaf1101)). Its
*K. pneumoniae* dashboard is populated from all public *K. pneumoniae*
genomes in Pathogenwatch; the authors state that purpose-of-sampling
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

## Why better reporting is not sufficient

The obvious remedy is fuller metadata: report the sampling frame, state
the selection criterion, use controlled vocabularies — the
Genomic Standards Consortium's MIxS checklists and environmental
packages were built for this purpose
([Yilmaz et al. 2011](https://doi.org/10.1038/nbt.1823))
(not read in full;
[Eloe-Fadrosh et al. 2024](https://doi.org/10.1007/978-1-0716-3838-5_20),
not read in full).
These are worth doing, and our reporting checklist is offered in that
spirit. But two of our results suggest reporting alone would not resolve
the problem.

First, design and selection are not separable in the deposited corpus.
No carriage survey deposited unscreened isolates and essentially no
sepsis cohort deposited screened ones, so even perfectly reported
metadata would leave the contrast unidentifiable. Identifiability is a
property of what was deposited, not of how it was described.

Second, conditioning on everything the record discloses leaves the
disagreement intact. Among five unscreened neonatal and paediatric
sepsis cohorts — identical design, identical selection — ESBL prevalence
ranges from 48.3% to 92.7%. We cannot say what drives that range.
Unmeasured study-level factors, genuine epidemiological differences
between these settings, or both are compatible with the data. But
whatever the cause, it is not something fuller reporting of design and
selection would have captured, because both were already held fixed.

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
([AFROSCREEN consortium 2026](https://doi.org/10.7189/jogh.16.03012))
(not read in full), and the SeqAfrica network — which generated part of
the Tanzanian contribution to this corpus — lists metadata completeness
among the challenges carried into its second phase
([Nilsson et al. 2025](https://doi.org/10.3389/fpubh.2025.1716498))
(not read in full). Groups with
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

*[Optional subsection — see note below.]*

During this analysis our own pipeline produced four plausible,
internally consistent and wrong results. A metadata-completeness check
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
filters as sampling decisions requiring justification.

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
([Cerdeira et al. 2026](https://doi.org/10.1093/nar/gkaf1101)). Our
results quantify why both matter — the first moves carbapenemase
prevalence 147-fold, and the second is the quantity that actually sets
the width of a regional confidence interval. We would add assembly
provenance as a third, on the evidence of Result 13.

For the field: a regional estimate drawn from public genomes should
state what it is an estimate of. On present evidence, for this region
and this organism, it is an estimate of deposition behaviour.

---

## References

Citations are given as DOI links in the text; the list below is for
convenience while drafting and would be reformatted to the target
journal's style. Every DOI was resolved and the returned title, first
author and year checked against the paper intended. None is recorded as
retracted or subject to an expression of concern.

1. AFROSCREEN consortium. Strengthening microbial genomics capacity in
   Africa for epidemic preparedness: key lessons from the AFROSCREEN
   programme. *J Glob Health* 2026;16:03012.
   https://doi.org/10.7189/jogh.16.03012 (not read in full)
2. Cerdeira LT, Dyson ZA, Sharma V, *et al.* AMRnet: a data
   visualization platform to interactively explore pathogen variants and
   antimicrobial resistance. *Nucleic Acids Res* 2026;54(D1):D691–D702.
   https://doi.org/10.1093/nar/gkaf1101
3. Eloe-Fadrosh EA, Mungall CJ, Miller MA, *et al.* A practical approach
   to using the Genomic Standards Consortium MIxS reporting standard for
   comparative genomics and metagenomics. *Methods Mol Biol*
   2024;2802:587–609. https://doi.org/10.1007/978-1-0716-3838-5_20
   (not read in full)
4. Lam MMC, Wick RR, Watts SC, Cerdeira LT, Wyres KL, Holt KE. A genomic
   surveillance framework and genotyping tool for *Klebsiella
   pneumoniae* and its related species complex. *Nat Commun*
   2021;12:4188. https://doi.org/10.1038/s41467-021-24448-3
   (not read in full)
5. Nilsson P, Gibson CT, Thornval NR, *et al.* SeqAfrica: empowering
   Africa's fight against antimicrobial resistance through genomics.
   *Front Public Health* 2025;13:1716498.
   https://doi.org/10.3389/fpubh.2025.1716498 (not read in full)
6. Pires J, Huisman JS, Bonhoeffer S, Van Boeckel TP. Increase in
   antimicrobial resistance in *Escherichia coli* in food animals
   between 1980 and 2018 assessed using genomes from public databases.
   *J Antimicrob Chemother* 2022;77(3):646–655.
   https://doi.org/10.1093/jac/dkab451
7. Yilmaz P, Kottmann R, Field D, *et al.* Minimum information about a
   marker gene sequence (MIMARKS) and minimum information about any (x)
   sequence (MIxS) specifications. *Nat Biotechnol* 2011;29(5):415–420.
   https://doi.org/10.1038/nbt.1823 (not read in full)

*Still to add when those sections are written:* a citation for the
Pathogen Detection pipeline and release, for the ENA Portal API, and for
the Clopper–Pearson interval. Source publications for the individual
study groups go in Supplementary Table S4, not here.

---

**Note on "What this analysis got wrong".** This subsection is unusual
in a research paper and some reviewers will consider it out of place.
It is also the strongest version of the argument, because it
demonstrates the failure mode rather than asserting it. Three options:
keep it as written; compress it to two sentences inside the Limitations
section; or cut it entirely and lose the demonstration. Recommend
keeping it and letting a reviewer object, since the objection is easy to
answer and the point is hard to make any other way. Worth asking the
supervisor before submission.
