# Discussion

*Draft, 27 December 2026. Roughly 1,500 words. No references are
inserted: every citation point is marked [CITE: …] so that each is
checked against the actual paper rather than filled from memory. The
subsection "What this analysis got wrong" is optional — see the note at
the end of this file.*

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

None of this reflects error by the depositing groups. The archives are
behaving as designed, and the studies are internally sound. The problem
arises only when records assembled under incompatible sampling frames
are pooled into a regional estimate, which is what a retrieval query
does by default.

## The estimand problem

Reports of regional lineage distributions and resistance prevalence
[CITE: representative examples of published regional KpSC estimates
drawn from public data] typically describe their corpus by its size and
its geographic span. Our results suggest neither quantity determines
what the estimate means.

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
the selection criterion, use controlled vocabularies [CITE: existing
metadata-standards work, e.g. MIxS / BioSample attribute packages].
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

This has a specific implication for low- and middle-income settings
[CITE: work on genomic surveillance capacity in Africa]. Groups with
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
recorded only in a lineage field, or absent. [CITE: any existing archive
proposals along these lines.]

For the field: a regional estimate drawn from public genomes should
state what it is an estimate of. On present evidence, for this region
and this organism, it is an estimate of deposition behaviour.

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
