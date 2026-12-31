# Abstract

*Draft, 29 December 2026. Structured, 323 words. If the target journal caps at 250, cut the quality-filter sentence.*

**Background.** Public sequence archives now hold enough *Klebsiella
pneumoniae* species complex (KpSC) genomes that regional lineage and resistance
estimates are routinely drawn from them. Archives record what was deposited but
not why those isolates were chosen, and the effect of that omission on regional
estimates has not been measured.

**Methods.** We retrieved all KpSC records from the European Nucleotide Archive
and NCBI Pathogen Detection release PDG000000012.2588 for the eight East
African Community member states plus Ethiopia (24–25 November 2026), yielding
3,510 deduplicated records across 85 BioProjects. We consolidated these into 64
study groups, classified each by sampling design and selection criterion from
published methods, genotyped the 2,636 records carrying an assembly with
Kleborate v3.2.4, compared eight retrieval strategies, and attempted read-level retrieval for 54 runs.

**Results.** No dominant lineage was identifiable: three genomes separated the
first and second most frequent sequence types. Carbapenemase prevalence ranged
114-fold across isolate-selection strata (0.78% to 88.9%). Design and selection
were strongly aliased (Cramér's V = 0.637), so the carriage-versus-invasive
contrast was not identifiable. Among five sepsis cohorts of identical design
and selection, ESBL prevalence still ranged 48.3% to 92.2% (p = 7.7 × 10⁻²⁰).
Quality filters acted on studies, not records: no centrally generated NCBI
assembly could fail a contig threshold, against 23 of 1,019 submitter-deposited
assemblies. Selection criteria were unrecoverable for 23% of genomes.
Read-level retrieval lost records invisibly: one run never finished transferring, and of the 53 that did, 48 assembled (90.6%) while
four Oxford Nanopore deposits and one run at 7.3-fold coverage could not be —
platform is a structured archive field that a taxon-and-country query simply
does not request, and depth is not a field at all. Those losses fell on
the designs that use long reads — outbreak transmission and methods
development, each 2 of 4 — while eight other designs lost none.

**Conclusions.** For this region and organism, no regional estimate is
currently identifiable from public genomes. Retrieval strategy should be
reported as a methodological choice with consequences, the number of
contributing studies alongside the number of genomes, and the isolate selection
criterion recorded at deposit.
