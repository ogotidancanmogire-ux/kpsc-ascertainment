# Introduction

*Draft, 27 December 2026. Roughly 900 words. References are the seven
verified for the Discussion plus two added here; DOIs resolved and
checked. Papers marked "(not read in full)" were cited from their
abstract alone, for existence claims only. One factual gap is flagged
in square brackets and must be filled from the retrieval log before
this goes further.*

The *Klebsiella pneumoniae* species complex (KpSC) is a leading cause of
healthcare-associated infection, neonatal sepsis and community-acquired
invasive disease, and the World Health Organization lists carbapenem-
resistant and third-generation-cephalosporin-resistant *K. pneumoniae*
among its critical-priority bacterial pathogens. In sub-Saharan Africa
its burden falls heavily on newborns: in a seven-country study of
culture-confirmed neonatal sepsis in low- and middle-income settings,
*K. pneumoniae* was the single most frequently isolated organism
([Sands et al. 2021](https://doi.org/10.1038/s41564-021-00870-7))
(not read in full). Treatment decisions in these settings are made
largely empirically, which places a heavy load on prevalence estimates:
what fraction of isolates carry an extended-spectrum β-lactamase, which
lineages are circulating, whether carbapenem resistance has arrived.

Increasingly those estimates are drawn from public sequence archives
rather than from purpose-designed surveillance. The infrastructure for
doing so is now mature. A standard genotyping framework exists for the
species complex and was introduced alongside an application to publicly
available *Klebsiella* genomes, presented explicitly as an illustration
of what systematic genomic surveillance could deliver
([Lam et al. 2021](https://doi.org/10.1038/s41467-021-24448-3))
(not read in full). Aggregation platforms now carry this further: AMRnet
computes pooled national annual resistance prevalence from public genome
data and presents it to a policy-facing audience, its *K. pneumoniae*
dashboard populated from all public *K. pneumoniae* genomes held in
Pathogenwatch
([Cerdeira et al. 2026](https://doi.org/10.1093/nar/gkaf1101)). The
practical barrier to producing a regional estimate from public data is
now close to zero: a single API query returns a corpus, and a single
pipeline genotypes it.

What that corpus represents is a different matter. Genomes reach a
public archive because some group chose to sequence those isolates and
chose to deposit them. Neither choice is random with respect to the
quantities an estimate is trying to measure. A study that sequenced
carbapenem-resistant isolates to characterise an outbreak deposits a
corpus in which carbapenem resistance is near-universal; a carriage
survey that screened stool for ESBL producers deposits one in which
ESBL carriage is near-universal; a neonatal sepsis cohort that
sequenced consecutive blood isolates deposits something closer to a
sample. All three arrive at the archive in the same format, are
returned by the same query, and are indistinguishable in the record
unless the depositing group said otherwise in free text or in a paper.

This has been recognised. In the closest prior treatment we are aware
of, global resistance trends in *Escherichia coli* from food animals
were inferred from 7,632 public genomes, and the authors screened each
genome's BioProject metadata — consulting the associated publication
where the metadata were insufficient — to code whether the originating
study had selected on resistance, on virulence or on particular strains.
They found their trends robust to the distinction, with a mean absolute
difference of 3.16% between estimates from the full and the non-selected
sets, and concluded that public archives can support global resistance
surveillance
([Pires et al. 2021](https://doi.org/10.1093/jac/dkab451)). Reporting
standards address the same problem from the other end, specifying the
contextual fields a deposit should carry
([Yilmaz et al. 2011](https://doi.org/10.1038/nbt.1823))
(not read in full).

Two things remain unexamined. The first is whether a small effect in one
organism and host generalises. Food-animal *E. coli* is sampled largely
through structured veterinary surveillance; East African KpSC is
sampled through a heterogeneous mixture of outbreak investigations,
carriage surveys, capacity-building deposits and clinical cohorts, and
the region's sequencing capacity is itself unevenly distributed and
donor-dependent
([AFROSCREEN consortium 2026](https://doi.org/10.7189/jogh.16.03012),
not read in full;
[Nilsson et al. 2025](https://doi.org/10.3389/fpubh.2025.1716498),
not read in full). There is no reason to expect the same magnitude.

The second is the retrieval step itself. Prior work takes the corpus as
given and asks what selection does within it. But a corpus is not given:
it is produced by a choice of archive, a choice of taxonomic query, a
decision whether to accept read-only deposits, and a set of quality
filters applied before analysis. Each of these is a methodological
choice with an effect, and each is typically reported in a single
sentence, if at all.

We therefore ask: how do retrieval strategy and study sampling influence
the conclusions drawn from public East African KpSC genomes? We
retrieved all KpSC records from the European Nucleotide Archive and from
the NCBI Pathogen Detection release PDG000000012.2588 for
[**inclusion rule — the countries queried and the criterion for
"East Africa"; confirm against the retrieval log. Note that nine
countries were queried and that Ethiopia is not an East African
Community member state, so the rule cannot be stated as EAC
membership**], deduplicated them to 3,510 records across 85 BioProjects,
classified those into 65 study groups by sampling design and isolate
selection criterion from the published methods where these existed, and
genotyped the 2,636 records carrying a deposited assembly under a single
pipeline. We then asked what changes when the retrieval strategy
changes: which archive, which species-assignment rule, which quality
threshold, and which definition of the outcome.

The result is not a corrected regional estimate. It is an argument that
for this region and this organism, no such estimate is currently
identifiable from public data, and a description of what would have to
change for one to be.
