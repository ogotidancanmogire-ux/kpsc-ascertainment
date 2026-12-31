## Attrition in a read-level reuse pipeline

Results 1 to 11 concern genomes that reached assembly. A corpus assembled from
reads rather than from submitted assemblies loses records before that point,
and the losses are not random with respect to the quantities an estimate is
trying to measure.

We selected 54 runs for read-level retrieval, drawn across the sampling designs and countries represented in the corpus. One did not complete its transfer within the retrieval budget and so never reached the assembler. Of the 53 runs that did transfer, 48 assembled successfully (90.6%) and five could not be; total attrition across the pipeline is therefore 6 of the 54 runs selected (11.1%). The five assembly failures fall into two mechanisms,
neither of which is visible in the record at retrieval.

**Sequencing platform.** Four runs were sequenced on Oxford Nanopore MinION:
ERR8007839 (Ethiopia, methods development, median 2,582 bp), ERR8007866
(Rwanda, methods development, 5,338 bp), SRR33251907 and SRR33251911 (Tanzania,
outbreak transmission, 2,980 and 2,640 bp). These satisfy every criterion in
our retrieval. They are KpSC, from countries in scope, deposited as reads, and
they download and pass integrity checks without error. A short-read assembler
cannot process them, and the failure surfaces only when the assembler aborts.

The archive is not at fault here, and that is the point. All four are correctly
declared `library_layout = SINGLE` in both ENA and NCBI, and
`instrument_platform = OXFORD_NANOPORE` is recorded for each and returned by
the ENA portal API on request. The information needed to exclude them, or to
route them to a long-read assembler, was available at retrieval and in a
structured field. Our query asked for taxon and country and did not ask for
platform, which is the conventional query and the one the tooling encourages.
The loss is therefore a property of the retrieval strategy rather than of the
record — the same claim this paper makes about selection criteria, arriving
here from a different direction. Adding `instrument_platform` to the requested
fields costs nothing and prevents all four failures. The loss is structured by
sampling design rather than spread across it: both Tanzanian long-read runs are
outbreak transmission studies, where long reads are the method of choice for
resolving plasmid context, and the remaining two are methods development. A
pipeline of this kind therefore removes transmission studies preferentially.

**Sequencing depth.** One run, SRR33931657 (Tanzania, sepsis cohort), is
Illumina NextSeq 550 data at 148 bp but provides 135,349 read pairs, approximately 7.3-fold
coverage of a 5.5 Mb genome. The assembly pipeline estimates genome size by
counting 21-mers observed more than ten times; at this depth the expected
21-mer coverage is 6.3-fold, so few k-mers reach that threshold, and the run
produced no contigs. We did not establish the depth at which this begins to
occur, and report only that it occurred here. Coverage is
computable from the record only after download; it is not a field that can be
filtered on in advance. This run is a sepsis cohort, one of the few designs in
this corpus that is unselected with respect to resistance within its own
sampling frame, and therefore one of the more informative records lost.

Together these remove 5 of the 53 runs that transferred, 9.4%. The direction matters more than the
magnitude. Both mechanisms act on designs that a resistance-prevalence estimate
most needs — transmission studies and an unselected clinical cohort — and
neither is detectable before the reads are on disk.

The attrition follows the mechanism, not chance (Figure 8). Every long-read
deposit in this sample sits in one of two designs: outbreak transmission (2 of
4 runs lost) and methods development (2 of 4). That is what long reads are for
— resolving plasmid context in transmission work, and benchmarking in methods
work — so the platform that defeats a short-read pipeline is chosen for
particular scientific questions, and those questions are lost with it. The two
remaining losses have unrelated causes and fall elsewhere: a sepsis cohort (9
of 10) and a group of unclassified design (5 of 6). Eight of the twelve designs
represented lost nothing, 30 runs in all. The per-design denominators here are
four runs or fewer in several cases, so we read the pattern from which designs
the long-read deposits sit in, not from the proportions. By country, Kenya (16 of 16) and Uganda (10 of 10)
lost nothing, against Ethiopia (7 of 8), Tanzania (11 of 14) and Rwanda (4 of
6). We do not read the country differences as a property of the countries: they
follow from which studies in each happened to deposit long reads, and the
numbers per country are small. The design pattern is the interpretable one,
because the mechanism is identifiable — long-read sequencing is chosen for the
questions those designs ask.

A third observation concerns the record rather than the data, and it has two
parts. Three runs were declared PAIRED but deposited a single short-read file:
3 of 54, 5.6%. There the metadata is simply wrong, and a pipeline that trusts
the field fails on all three and attributes the failure to the data.

The second part is subtler, because the metadata is right. File naming is not
uniform across the archive. The two SRA-brokered single-file runs are served as
`SRR33251907_1.fastq.gz` and `SRR33251911_1.fastq.gz`, while the ENA-native
single-file runs are served as `ERR8007839.fastq.gz` and `ERR8007866.fastq.gz`,
with no suffix at all — the same `library_layout = SINGLE` declaration, two
different naming conventions. A pipeline that infers
pairing from filenames — a common shortcut, and the one we had written —
therefore looks for a mate that was never deposited, and fails on runs whose
`library_layout` declaration was accurate throughout. Correct metadata is not
sufficient: the files have to be inspected. We route on the files present on
disk for this reason, and record it because the failure is silent and
attributes itself to the deposit.

One run, ERR3938686 (Rwanda), did not complete its transfer. Its two files
total approximately 1.3 GB and the measured rate fell to about 1 kB/s, at which
the transfer would not finish within any plausible budget. This is the
throughput constraint reported above rather than a property of the deposit, and
it is recorded as a transfer failure rather than an assembly failure.

A fourth observation is methodological. In executing this test we encountered
five further assembly failures that arose from the execution environment rather
than from the deposited data: one from a shell pattern that matched no file and
was passed to the assembler as though it were one, and four from a scratch
directory placed on a memory-backed filesystem that filled during assembly.
Every one of these produced the same terminal message as the genuine failures
reported above - that the assembler returned no contigs - and they were
separable from the genuine failures only by examining sequencing read lengths
and assembler logs directly. We report this because the failure message carries
no information about its own cause. An analysis that records assembly outcomes
as counts, without recording why each failure occurred, cannot distinguish
attrition that is a property of the deposited data, and therefore a feature of
the archive, from attrition that is a property of the machine the analysis ran
on. All five were diagnosed, the environment was corrected, and the runs were reassembled successfully. They are among the 48 that assembled. They are not among the five assembly failures reported above, and none of them is the run that did not transfer: the two sets are disjoint and must not be added together. We therefore recommend recording a cause alongside each failure; this is
taken up in the Implications.
