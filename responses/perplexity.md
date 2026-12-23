Short-amplicon PCR and Sanger sequencing do not give a complete picture of on-target integrity, and Kosicki et al. (2018) is the evidence. In their PigA data, 10 of 48 alleles carried deletions over 250 bp. Also, 23 of 133 recovered alleles carried a second lesion away from the cut site, and 8 of 141 clones gave no allele at all.

I took the numbers from the main text of the paper. I did not open the supplementary tables or the per-allele data files, so the figure and table references below come from the text and figure legends.

Quantitative Results
Q1: the exonic gRNA, 48 alleles from PigA-deficient cells. The exonic gRNA caused 97% PigA loss. The denominator for every percentage below is 48.

Category	Numerator	Calculation	Result
Deletions >250 bp (up to 6 kb)	10	10/48	20.8%
Indels <50 bp	32	32/48	66.7%
Not in either category	6	48 − (10 + 32)	12.5% (6/48)
Observed: the 10/48 and 32/48 counts are reported by the authors. The 20.8% and 66.7% figures are my calculations. The paper says "more than 20%" and "two thirds."

Derived: the 6 remaining alleles come from subtraction.

What can be concluded: these 6 alleles must fall outside "<50 bp indel" and ">250 bp deletion." They could be 50–250 bp deletions, complex events, or something else.

What cannot be concluded: the 6 alleles cannot be assigned to a class from the reported numbers alone. They also cannot be called benign or damaging without the per-allele annotation in the supplementary data.

Q2: 133 recovered alleles. The paper reports 23 of 133 recovered alleles with additional lesions (SNPs, indels, large deletions and insertions) not contiguous with the cut-site lesion. In 13 of those 23, the only exonic lesion detected was non-contiguous with the cut site.

Quantity	Numerator	Denominator	Calculation	Result
Alleles with a non-contiguous lesion	23	133 recovered alleles	23/133	17.3%
Alleles whose only exonic lesion was non-contiguous	13	23 alleles with a non-contiguous lesion	13/23	56.5%
Same subgroup, relative to all recovered alleles	13	133 recovered alleles	13/133	9.8%
The 13-allele subgroup is a share of the 23 in the paper, so the 56.5% figure uses 23 as its denominator. The 9.8% figure is my own recalculation against all 133 alleles.

Experimental Populations and Selection Bias
Q3: comparing the 48-allele and 133-allele analyses.

48-allele analysis: it came from one exonic gRNA, and the alleles came from PigA-deficient cells. The aim was to estimate large-deletion frequency "without strong selection for that outcome."

133-allele analysis: the 141 single-cell clones came from "selected gRNAs". Primers were placed progressively further apart, up to 16 kb, until an amplicon was obtained. The readout was a different one: lesions at distal sites, not deletion size.

Different questions: the two analyses measure different things. One is the fraction of large deletions. The other is the fraction of alleles with a second, non-contiguous lesion.

Different denominators: the first uses all 48 alleles. The second uses the 133 recovered alleles out of 141 clones.

Different recovery methods: I could not confirm from the text that the 48 alleles were recovered the same way as the 133. So the frequencies are not directly comparable estimates of "genomic damage." They are two separate lower bounds on different kinds of damage.

Q4: can the 20.8% large-deletion frequency be generalized to all edited cells? No.

Selection step: the alleles came from cells already selected for PigA loss. That selection favors alleles that disrupt the gene, so it would enrich for deletions that remove exon 2.

Dependence on the gRNA: one exonic gRNA was used. Another commentary reads the same data as roughly 20% "large" (>250 nt) alleles across all sgRNAs. The rate is clearly guide-specific.

Assay limits: PigA is X-linked in male ES cells, so only one allele is present and its loss is easy to detect. That need not hold at autosomal loci. Even so, the authors saw one-allele-only outcomes in 18 Cd9 clones.

Reasonable use: the figure shows that large deletions occur at substantial frequency. It is not a population rate for all edited cells.

Allele-Recovery and Missing-Data Analysis
Q5. The denominator is 141 single-cell clones.

a. Recovered alleles: 133/141 = 94.3%, reported as 94%. This is observed.

b. Cases with no allele from exon-spanning PCR: 141 − 133 = 8. The paper states "eight cases" explicitly. This is observed.

c. Lower bound, assuming none of the 8 had an additional lesion: 23/141 = 16.3%. This is conditional.

d. Upper bound, assuming all 8 had one: (23 + 8)/141 = 31/141 = 22.0%. This is conditional.

e. Extra information on the 8 cases: the authors ran extra PCRs on each end of the PigA locus (Fig. S3A, grey primers). In 3 cases, only one end or neither end amplified, which suggests a larger deletion. In the other 5, both ends amplified.

f. Can the exact count be established? No. The end-PCRs are only diagnostic. They do not reveal whether a second lesion exists, only hint at a larger deletion in 3 cases. The true count in the 8 unresolved clones lies anywhere from 0 to 8.

g. Effect of incomplete recovery: the 17.3% figure (23/133) describes recovered alleles only. Alleles that failed amplification are probably not random. They are likely enriched for large deletions or rearrangements that remove or move the primer sites. This means the reported frequencies are probably underestimates. That is an interpretation, not an observation.

The bounds in c and d use 141 as the denominator, where the paper's figure uses 133. They are therefore not directly comparable to 17.3%.

Limitations of Conventional Genotyping
Q6: why short-amplicon PCR and sequencing can mislead.

Large deletions: a deletion that removes a primer site gives no product. It can also leave a shorter product that looks like a valid edit. The authors had to move primers out to 16 kb to find alleles. The reported deletions reached 6 kb.

Distal lesions: the 23 alleles with non-contiguous lesions would be missed by amplicons centered on the cut site. A short amplicon cannot see them.

Structural rearrangements: the paper describes inversions, duplications and insertions from elsewhere in the genome. One class mapped to the PigA locus and spanned 11 bp to 2.5 kb. The paper also reports crossover events.

Primer-site disruption: the 8 clones with no exon-spanning product (3 of them with a missing end) show this directly.

Amplification and recovery bias: PCR favors shorter products. A heterozygous or hemizygous sample can look homozygous if one allele drops out. The authors noted one-allele-only detection in 18 Cd9 clones.

Q7: is deletion size alone enough to predict detection? No. Detection depends on where the deletion sits relative to the primers, not only on how big it is.

A 300 bp deletion that removes a primer site can be invisible to the assay.

A 5 kb deletion that sits entirely between the primers can leave the primers intact. It would then yield a smaller product and be detected.

Whether a deletion is detected also depends on amplicon length, allele zygosity and the primers used.

Implications for Therapeutic Genome Editing
Q8. Short-amplicon sequencing alone is not enough to establish genomic integrity. The paper shows lesions that such assays cannot see: large deletions, distal lesions and rearrangements. Even the authors' own best method left 8 of 141 clones unresolved.

Q10: what the paper supports and what it does not.

Directly supported by the experiments:

Large deletions up to 6 kb occurred in 10/48 alleles.

23/133 recovered alleles carried non-contiguous lesions.

8/141 clones had no allele from the exon-spanning PCR.

Dependent on sampling and recovery assumptions:

The true proportion of complex alleles is probably higher than 17.3%.

The 20.8% large-deletion rate applies only to PigA-negative cells and one gRNA.

The unresolved 8 clones may be enriched for damage.

Clinical risks that need validation in a specific therapeutic context:

Damage to a tumor suppressor or a nearby regulatory element.

Loss of heterozygosity.

Rearrangements in primary cells. The paper's primary-cell data are from mouse hematopoietic progenitors, not therapeutic human cells.

Whether these frequencies hold at the target locus, for the guide and delivery method used.

Proposed Genomic Validation Strategy
The following is my own proposal, not something the paper tests.

Deep amplicon sequencing of the cut site. It quantifies small indels accurately. It cannot see large events that remove a primer site.

Long-range PCR with tiled primers, plus long-read sequencing (nanopore or PacBio). This is the paper's own approach. It resolves deletions of many kilobases and complex alleles. It still depends on primer sites and on amplification of long products.

Digital PCR or qPCR copy-number assays at several distances from the cut site. They give a quantitative estimate of allele loss without needing a full amplicon. They report only copy number, not structure.

Whole-genome or linked-read sequencing, or optical mapping. These find translocations, loss of heterozygosity and distal events without primers. Coverage and cost limit sensitivity to rare events in a mixed population.

SNP-array or karyotype analysis for chromosome-scale loss and monosomy. This has low resolution for small events.

Single-cell clones allow allele-level analysis. Bulk populations need methods that report frequencies, such as long-read amplicon counting.

Limitations and Uncertainties
Generalization: the data are from mouse ES cells, one X-linked locus and selected guides. The paper includes human RPE1 and mouse hematopoietic data, but the 48- and 133-allele numbers are from the PigA ES-cell work.

Unreported denominators: I could not confirm from the text how the 48 alleles relate to the 141 clones. They may be a separate set.

The 6 unclassified alleles in the 48-allele set cannot be characterized from the main text. The per-allele annotation sits in the supplementary data, which I did not open.

Possible underestimate: both frequencies are probably underestimates because of failed amplification. The size of that underestimate cannot be established from the paper.

Conditional bounds: the 16.3–22.0% range is an assumption-based calculation, not an experimental result.
