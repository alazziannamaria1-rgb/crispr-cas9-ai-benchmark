1. Quantitative Results
Reference: Kosicki, M., Tomberg, K. & Bradley, A. (2018). Repair of double-strand breaks induced by CRISPR–Cas9 leads to large deletions and complex rearrangements. Nature Biotechnology, 36, 765–771. DOI: 10.1038/nbt.4192.

The central conclusion of this study is that conventional short-range PCR followed by sequencing can substantially underestimate genomic alterations following CRISPR–Cas9 editing. The authors identified not only small insertions and deletions (indels), but also large deletions, insertions, inversions and non-contiguous genomic lesions. 
Nature+1


An important distinction throughout this analysis is that the study uses different experimental populations and different allele-recovery strategies. Consequently, the 48-allele and 133-allele datasets should not automatically be treated as equivalent samples of edited cells.
Question 1. Analysis of 48 alleles
Experimental observation · Supplementary Figure 2D

The authors analysed 48 alleles recovered from PigA-deficient mouse embryonic stem (ES) cells edited using an exonic gRNA.

They reported:
- 32 alleles containing indels smaller than 50 bp.
- 10 alleles containing deletions larger than 250 bp, extending up to approximately 6 kb.
The quantitative results are:
Category	Numerator	Denominator	Percentage
Deletions greater than 250 bp	10	48	20.83%
Indels smaller than 50 bp	32	48	66.67%
Not accounted for by these categories	6	48	12.50%
Calculations:
\[
\frac{10}{48}\times100=20.83\%
\]

\[
\frac{32}{48}\times100=66.67\%
\]

\[
48-(10+32)=6
\]

\[
\frac{6}{48}\times100=12.50\%
\]

Interpretation of the remaining six alleles

The six alleles represent outcomes that are not accounted for by the two explicitly reported categories. They should not automatically be classified as wild-type, unedited or structurally normal alleles.

The two reported categories are not an exhaustive description of all possible editing outcomes. Other possibilities include larger insertions, complex rearrangements, combinations of sequence alterations and other lesions.

Importantly, the publication does not provide sufficient information in this particular quantitative summary to assign all six alleles to a specific molecular category. Their precise nature should therefore remain unclassified rather than being inferred.

PubMed Central (PMC)+1
Question 2. Analysis of 133 recovered alleles
Experimental observation · Figure 2C and Supplementary Tables 2–3

Among the 133 recovered PigA alleles, the authors identified 23 containing additional genomic lesions that were non-contiguous with the lesion at the Cas9 cleavage site.

These additional lesions included:
- Single-nucleotide polymorphisms (SNPs).
- Small insertions and deletions.
- Large deletions.
- Insertions.
1. Frequency of alleles containing additional non-contiguous lesions
\[
\frac{23}{133}\times100=17.29\%
\]

Therefore:
- Numerator: 23 alleles.
- Denominator: 133 recovered alleles.
- Percentage: 17.29%.
2. Subgroup with only a non-contiguous exonic lesion

Of the 23 alleles with additional non-contiguous lesions, 13 had their only detected exonic lesion located away from the cleavage-site lesion.
\[
\frac{13}{23}\times100=56.52\%
\]

Therefore:
- Numerator: 13 alleles.
- Denominator: 23 alleles containing additional non-contiguous lesions.
- Percentage: 56.52%.
For completeness, this subgroup represents the following proportion of all recovered alleles:
\[
\frac{13}{133}\times100=9.77\%
\]

Measurement	Numerator	Denominator	Percentage
Additional non-contiguous lesions	23	133	17.29%
Only detected exonic lesion non-contiguous	13	23	56.52%
Same subgroup among all recovered alleles	13	133	9.77%
Biological significance

These results are particularly important because they demonstrate that the genomic consequences of Cas9 cleavage are not necessarily confined to the immediate vicinity of the target site.

In 13 cases, analysing only the cleavage-site region would not have revealed the only detected exonic lesion. Such alleles could consequently have been misclassified as functionally intact at the exon if conventional local genotyping had been used.

This finding directly challenges the assumption that sequencing a short amplicon surrounding the cleavage site is sufficient to characterize on-target genomic integrity. 
PubMed Central (PMC)+1

2. Experimental Populations and Selection Bias
Question 3. Comparison of the 48-allele and 133-allele analyses
Although both analyses concern CRISPR–Cas9 editing at the PigA locus in mouse ES cells, they differ in experimental design, selection and analytical scope.
Characteristic	48-allele analysis	133-allele analysis
gRNA strategy	Exonic gRNA	Multiple selected gRNA conditions
Starting population	PigA-deficient cells	PigA-deficient single-cell clones
Selection	Functional selection for loss of PigA	Selection for PigA deficiency
Main analytical objective	Quantify large deletions following exonic targeting	Characterize diversity of recovered alleles
Main observation	10/48 deletions larger than 250 bp	23/133 alleles with additional non-contiguous lesions
Analytical method	Allele characterization	Progressively expanded PCR and Sanger sequencing
The 48-allele analysis was specifically designed to investigate large deletions following exonic targeting. The exonic gRNA caused approximately 97% PigA loss.

The 133-allele analysis encompassed a broader collection of recovered alleles. Importantly, 93 of these alleles arose following editing with single intronic gRNAs.

For the latter analysis, the authors progressively increased the distance between PCR primers, using amplicons of up to 16 kb, before sequencing the recovered products using Sanger sequencing.

This approach enabled the characterization of a wider range of structural outcomes than conventional short-amplicon sequencing. 
PubMed Central (PMC)+1


Can the reported frequencies be directly compared?

No. The frequencies of 20.83% and 17.29% describe different molecular outcomes in different analytical populations.

Specifically:
- 20.83% represents alleles with deletions larger than 250 bp among 48 recovered alleles from PigA-deficient cells edited using an exonic gRNA.
- 17.29% represents alleles with additional non-contiguous lesions among 133 recovered alleles from a broader set of experimental conditions.
These percentages measure different categories of genomic damage. They also have different denominators and experimental selection histories.

Furthermore, both populations were enriched for cells with loss of PigA function. They are not representative random samples of all Cas9-edited cells.

Consequently, neither percentage should be interpreted as an unbiased estimate of the overall frequency of genomic damage across all edited cells.
Question 4. Generalizability of the large-deletion frequency
The observed frequency of large deletions in the 48-allele analysis cannot be directly generalized to the entire population of CRISPR-edited cells.

There are several reasons.

1. Functional selection

The authors isolated PigA-deficient cells following editing.

Because PigA is X-linked and the mouse ES cells used were male (XY), the locus was functionally hemizygous. A single damaging alteration could therefore produce a loss-of-function phenotype.

This selection enriches for editing outcomes that disrupt PigA function.

2. Selection for particular editing outcomes

An exonic gRNA was used, resulting in approximately 97% PigA loss.

The analysed population therefore reflects cells that survived the experimental procedure and exhibited loss of PigA expression, rather than all cells exposed to Cas9.

3. Exclusion of cells retaining PigA expression

Cells containing small, functionally tolerated alterations or no detectable damaging alterations would not necessarily enter the PigA-deficient population.

Consequently, the distribution of genomic outcomes in the selected cells may differ substantially from the distribution in the total edited population.

4. Allele-recovery bias

The analysis also depended on successful recovery and sequencing of genomic alleles. Alterations that interfere with PCR amplification can be underrepresented.

Interpretation

The 10/48 result establishes that large deletions were common among the analysed PigA-deficient alleles. It does not establish that 20.83% of all cells exposed to CRISPR–Cas9, or even all successfully edited cells, contained large deletions.

The authors themselves discuss this selection issue and use the exonic-guide results to contextualize the frequency of PigA loss associated with intronic guides. 
PubMed Central (PMC)+1

3. Allele-Recovery and Missing-Data Analysis
Question 5. Analysis of 141 attempted single-cell clone characterizations
The authors attempted to characterize 141 PigA alleles from single-cell clones.

They used PCR primer pairs positioned progressively further apart around the target region, extending the amplification range to approximately 16 kb.
(a) Number and percentage of successfully recovered alleles
The authors successfully recovered and characterized 133 alleles.
\[
\frac{133}{141}\times100=94.33\%
\]

- Successfully recovered: 133.
- Total attempted: 141.
- Recovery rate: 94.33%.
The publication reports this as approximately 94%. 
PubMed Central (PMC)+1

(b) Number of cases without a recovered allele
\[
141-133=8
\]

Therefore, eight cases did not yield a recoverable allele using the exon-spanning PCR strategy.
\[
\frac{8}{141}\times100=5.67\%
\]

The unresolved cases represent 5.67% of all attempted analyses.
(c) Conditional calculation: assuming none of the unresolved cases contained additional non-contiguous lesions
The 23 additional non-contiguous lesions were experimentally identified among the 133 recovered alleles.

If none of the eight unresolved cases contained an additional non-contiguous lesion, the number of such cases would remain 23.
\[
\frac{23}{141}\times100=16.31\%
\]

Conditional scenario 1
- Numerator: 23.
- Denominator: 141.
- Assumption: zero additional lesions among the eight unresolved cases.
- Estimated proportion: 16.31%.
This is a hypothetical calculation, not an experimentally measured frequency.
(d) Conditional calculation: assuming every unresolved case contained an additional non-contiguous lesion
Under the opposite extreme assumption, all eight unresolved cases would contain additional non-contiguous lesions.

The total would therefore be:
\[
23+8=31
\]

\[
\frac{31}{141}\times100=21.99\%
\]

Conditional scenario 2
- Numerator: 31.
- Denominator: 141.
- Assumption: all eight unresolved cases contained additional non-contiguous lesions.
- Estimated proportion: 21.99%.
This is also hypothetical and should not be presented as an experimentally observed frequency.
(e) Additional experimental information about unresolved cases
The authors performed additional diagnostic PCR experiments using primers targeting the two ends of the PigA locus.

These experiments provided important information about the eight unresolved cases.
Diagnostic outcome	Number of cases	Interpretation
One end or neither end could be amplified	3	Consistent with a larger deletion
Both ends could be amplified, but no connecting product was obtained	5	Consistent with translocation, inversion or large insertion
Total unresolved cases	8	No allele recovered using exon-spanning PCR
Thus, the unresolved cases were not simply ignored. The authors obtained additional evidence suggesting that structural alterations were present.

However, these diagnostic PCR results did not provide complete molecular characterization of the eight alleles. 
ResearchGate+1

(f) Can the exact number of additional non-contiguous lesions be established?
No.

Although the diagnostic PCR results support the possibility of major structural alterations, they do not establish the precise genomic architecture of the unresolved alleles.

In particular:
- The three cases with failed amplification at one or both ends are consistent with large deletions.
- The five cases with amplification at both ends but no connecting product may contain translocations, inversions or large insertions.
- The exact breakpoints, affected genomic regions and relationships between the different lesions remain unresolved.
It is therefore not scientifically justified to classify all eight cases as confirmed additional non-contiguous lesions.

Equally, it would be inappropriate to assume that none contained such lesions.
(g) Effect of incomplete allele recovery on frequency estimates
Incomplete allele recovery introduces ascertainment bias.

The experimentally observed 23/133 frequency is conditional on successful allele recovery.

If alleles containing more extensive structural alterations are less likely to amplify, they may be systematically underrepresented.

The unresolved cases are particularly important because the additional diagnostic PCR results suggest that some may contain large-scale genomic rearrangements.

Therefore, the 17.29% observed frequency should be interpreted as the frequency among recovered alleles, rather than the definitive frequency among all attempted clones.

The two conditional calculations (16.31–21.99%) illustrate the uncertainty under two extreme assumptions. They do not constitute a statistically established confidence interval or a complete estimate of the true frequency.

Importantly, the actual frequency could depend on how many unresolved alleles contained additional non-contiguous lesions and how many such lesions were missed by the recovery strategy.
4. Limitations of Conventional Genotyping
Question 6. Why conventional short-amplicon PCR and sequencing are insufficient
Conventional PCR-based genotyping generally amplifies a short genomic region surrounding the Cas9 cleavage site, followed by Sanger or short-read sequencing.

Although this approach is useful for detecting small insertions and deletions, it has several limitations when assessing genomic integrity.

1. Large deletions

Large deletions can extend beyond the region covered by the PCR primers.

Depending on their size and position, they can:
- Remove the entire amplified region.
- Remove one or both primer-binding sites.
- Produce an unexpectedly large or small PCR product.
- Prevent amplification of the affected allele entirely.
For example, Kosicki et al. identified deletions extending up to 9.5 kb in the intronic-guide experiments and up to 6 kb in the exonic-guide analysis.

A conventional short-amplicon assay may therefore fail to recover these alleles or may preferentially amplify an unaffected allele in a diploid system.

2. Distal genomic alterations

A particularly important observation was the identification of lesions non-contiguous with the Cas9 cleavage-site lesion.

The authors identified 23 such alleles among 133 recovered alleles.

In 13 cases, the only detected exonic lesion was non-contiguous with the cleavage-site lesion.

This demonstrates that an apparently normal sequence around the target site does not necessarily indicate an intact gene.

A PCR assay restricted to the immediate cleavage-site region could miss these alterations completely.

3. Structural rearrangements

Cas9-induced double-strand breaks can produce complex repair outcomes rather than simple insertions and deletions.

The study identified:
- Inversions.
- Large insertions.
- Duplications.
- Complex combinations of deletions and insertions.
- Lesions involving DNA sequences originating from other genomic regions or exogenous sequences.
These alterations can disrupt genomic architecture without necessarily producing an easily detectable change in a short PCR amplicon.

For example, an inversion involving an exon could leave the local cleavage-site sequence apparently intact while altering the orientation and organization of the affected genomic region.

4. Primer-binding-site disruption

PCR requires intact primer-binding sites.

If a deletion or rearrangement removes a primer-binding site, the affected allele may not amplify.

This creates an important interpretative problem: absence of a PCR product does not necessarily mean that the genomic region is absent because of a simple deletion. It may also reflect a more complex structural alteration.

Similarly, if one allele fails to amplify while another amplifies normally, the resulting sequencing data may misleadingly suggest that the successfully amplified allele represents the complete genotype.

This is particularly relevant when analysing diploid cells, where preferential amplification can conceal an altered allele.

5. Amplification and allele-recovery bias

PCR amplification is not equally efficient for all genomic templates.

Shorter amplicons may be preferentially amplified over longer ones, while complex rearrangements and altered primer-binding sites can prevent recovery entirely.

Kosicki et al. demonstrated this limitation directly: eight of the 141 attempted allele characterizations could not be recovered using the exon-spanning PCR strategy.

Additional diagnostic PCR experiments suggested that these unresolved cases could contain substantial structural alterations.

Therefore, the recovered alleles may not represent the full diversity of genomic outcomes.

Overall interpretation

Short-amplicon PCR and sequencing are appropriate for identifying small local sequence alterations but cannot independently establish comprehensive on-target genomic integrity.

The findings of Kosicki et al. demonstrate that genomic damage can extend beyond the cleavage site and involve alterations that conventional PCR-based approaches are poorly equipped to detect. 
Nature+1

Question 7. Is deletion size alone sufficient to predict PCR detection?
No. Deletion size alone is insufficient to determine whether an alteration will be detected by a particular PCR-based genotyping assay.

Detection depends on the relationship between the deletion and the position of the primers, as well as the amplification conditions and assay design.

Consider three possible situations:

Scenario 1: Deletion entirely within the amplified region
Deletion removes internal sequence but preserves both primer-binding sites.
Potentially detectable
The PCR product may still be generated, but it will be shorter than the wild-type product. The deletion can be identified through amplicon size or sequencing.

Deletion removes a primer-binding site.
Potential amplification failure
Even a relatively small deletion can prevent amplification if it overlaps a primer-binding site.

Deletion outside the amplified region.
Potentially undetected
The local amplicon can remain completely normal despite a substantial deletion elsewhere in the locus.

These scenarios demonstrate that PCR detection is determined by the genomic position of the alteration relative to the primers, rather than simply by its size.

For example, a 100-bp deletion overlapping a primer-binding site could prevent amplification, whereas a much larger deletion outside the amplified region might remain undetected.

Furthermore, PCR product size alone cannot reliably distinguish all structural variants. Inversions, translocations and complex insertions may require different primer configurations or complementary methods.

Conclusion: Assay design, primer location, amplification efficiency and genomic architecture must all be considered when evaluating whether a particular deletion will be detected.
5. Implications for Therapeutic Genome Editing
Question 8. Is short-amplicon sequencing sufficient to establish genomic integrity?
No. Short-amplicon sequencing alone does not provide sufficient evidence to establish genomic integrity following therapeutic CRISPR–Cas9 editing.

The findings of Kosicki et al. provide several reasons for this conclusion.

First, the identification of deletions exceeding 250 bp in 10 of 48 analysed alleles demonstrates that editing outcomes can extend well beyond the small indels generally expected from Cas9-mediated non-homologous end joining.

Second, the identification of 23 alleles with additional non-contiguous lesions demonstrates that genomic alterations may occur outside the immediate cleavage-site region.

Third, the identification of inversions, insertions and complex rearrangements demonstrates that repair outcomes can involve substantial changes to genomic architecture.

Finally, the inability to recover eight of 141 attempted alleles highlights an additional limitation: some of the most structurally altered alleles may be systematically excluded from conventional PCR-based characterization.

Therapeutic implications

For therapeutic genome editing, an apparently correct short amplicon sequence should not be interpreted as proof that the entire targeted genomic region remains intact.

Potential consequences of undetected alterations include:
- Disruption of neighbouring genes or regulatory elements.
- Altered gene expression and transcript processing.
- Loss of tumour-suppressor gene function.
- Chromosomal instability.
- Abnormal gene dosage.
- Creation of oncogenic rearrangements or other potentially pathogenic genomic configurations.
These are potential clinical risks, not outcomes demonstrated in patients by this particular study.

The relevance of each risk depends on the therapeutic target, the cell type, the genomic location, the editing strategy and the characteristics of the final cell product.

The authors' findings therefore support the need for broader genomic characterization before therapeutic application. 
Nature+1

6. Proposed Genomic Validation Strategy
Question 9. Complementary validation strategy
A robust validation strategy should combine methods capable of identifying small sequence alterations with methods designed to detect larger structural variants and genomic rearrangements.

No single method is sufficient for all possible editing outcomes.

I would propose the following integrated approach.
Method	Main contribution	Important limitations
Short-amplicon NGS	Sensitive detection of small indels and local substitutions	Misses distal lesions and may fail to recover large rearrangements
Long-range PCR	Detection of larger deletions and altered genomic configurations	Depends on intact primer sites and can miss complex or very large events
Long-read sequencing	Characterization of large deletions, inversions, insertions and complex rearrangements	Coverage, sequencing errors, mapping difficulties and PCR bias can limit sensitivity
Whole-genome sequencing (WGS)	Genome-wide assessment of structural and sequence alterations	Short-read WGS may miss repetitive or complex structural variants and low-frequency events
Copy-number analysis	Detection of deletions, duplications and abnormal genomic dosage	Does not always identify precise breakpoints or balanced rearrangements
Karyotyping	Detection of large chromosomal abnormalities	Limited resolution for smaller alterations
RNA sequencing	Identification of abnormal transcripts, altered splicing and gene-expression consequences	Does not directly establish the underlying DNA architecture
1. Short-amplicon next-generation sequencing

This method should be used to characterize small insertions, deletions and substitutions around the intended editing site.

It provides sensitive quantification of common local editing outcomes and can identify low-frequency variants within a mixed cell population.

However, it should be considered a complementary assay rather than a comprehensive genomic validation method.

2. Long-range PCR

Multiple primer pairs should be designed at increasing distances from the cleavage site.

This strategy can identify deletions extending beyond the conventional short-amplicon region and can help characterize alterations affecting the surrounding genomic architecture.

The approach is consistent with the strategy used by Kosicki et al., who progressively increased primer spacing to recover alleles spanning regions of up to 16 kb.

Nevertheless, long-range PCR remains dependent on primer-binding-site integrity and successful amplification.

3. Long-read sequencing

Long-read sequencing, using platforms such as PacBio HiFi or Oxford Nanopore, should be incorporated to characterize larger structural alterations.

Its principal advantages include:
- Detection of large deletions.
- Identification of inversions.
- Characterization of large insertions.
- Resolution of complex rearrangements.
- Identification of breakpoint junctions.
- Detection of genomic sequence inserted at the target site.
Importantly, targeted long-read sequencing can provide a more complete view of the edited locus than conventional short-read sequencing.

However, sequencing coverage, library preparation and alignment quality must be carefully controlled. PCR-free approaches are preferable where feasible to reduce amplification-related bias.

4. Whole-genome sequencing

WGS should be considered to investigate genomic alterations extending beyond the targeted locus.

It can help identify:
- Unexpected structural variants.
- Large deletions and duplications.
- Chromosomal rearrangements.
- Potential off-target alterations.
- Changes involving other genomic regions.
Short-read WGS provides broad genomic coverage but has limitations when resolving complex rearrangements, repetitive regions and exact structural breakpoints.

Combining WGS with long-read sequencing would therefore provide more comprehensive structural characterization.

5. Copy-number analysis

Methods such as digital droplet PCR (ddPCR), quantitative PCR and SNP-array-based analysis can be used to investigate genomic copy-number changes.

For example, ddPCR assays targeting several positions across the edited locus could identify loss of specific genomic segments.

However, copy-number analysis alone cannot distinguish all structural rearrangements or establish their precise breakpoints.

6. Karyotyping

Conventional karyotyping or complementary cytogenetic approaches should be used when the therapeutic cell type and application warrant investigation of large chromosomal abnormalities.

These methods can detect major chromosomal changes that might not be apparent from local sequencing.

Their principal limitation is relatively low resolution compared with sequencing-based methods.

7. RNA sequencing

RNA sequencing provides functional information about the consequences of editing.

It can reveal:
- Abnormal splicing.
- Altered transcript abundance.
- Unexpected transcript structures.
- Dysregulation of neighbouring genes.
- Potential functional consequences of structural alterations.
Nevertheless, RNA sequencing cannot replace DNA-based validation because genomic lesions may not produce detectable transcriptional changes under the experimental conditions.
Recommended integrated workflow
CRISPR-edited therapeutic cell population
Initial characterization and quality control
Local sequence analysis
Amplicon NGSSmall indels and substitutions


Structural analysis
Long-range PCR and long-read sequencingDeletions, insertions and rearrangements


Genome-wide analysis
WGS and copy-number profilingUnexpected genomic alterations


Functional analysis
RNA sequencingExpression and splicing consequences



Integrated genomic and functional assessment
Interpretation of editing outcomes and therapeutic safety

The final validation strategy should be adapted to the intended therapeutic application, the cell type and the acceptable level of residual genomic risk.

For a therapeutic cell product, I would prioritize combining targeted long-read sequencing, local deep sequencing, copy-number analysis and genome-wide structural-variant assessment. Functional RNA analysis would provide an additional layer of evidence.
7. Limitations and Uncertainties
Question 10. Distinguishing experimental findings, assumptions and clinical risks
A critical interpretation of Kosicki et al. requires separating three levels of evidence.
1. Experimental conclusions directly supported by the study
The following conclusions are supported by the experimental observations:
- CRISPR–Cas9 editing at the PigA locus generated deletions substantially larger than conventional small indels.
- In the exonic-guide analysis, 10 of 48 recovered alleles (20.83%) contained deletions larger than 250 bp.
- Among 133 recovered alleles, 23 (17.29%) contained additional lesions non-contiguous with the cleavage-site lesion.
- In 13 of these 23 cases (56.52%), the only detected exonic lesion was non-contiguous with the cleavage-site lesion.
- Structural outcomes included inversions, insertions, duplications and complex rearrangements.
- Eight of 141 attempted allele characterizations could not be recovered using exon-spanning PCR.
- Additional diagnostic PCR experiments suggested that these unresolved cases could contain substantial structural alterations.
The study also extended its investigation beyond mouse ES cells. The authors reported large deletions and complex alterations in mouse hematopoietic progenitors and a human differentiated retinal pigment epithelial cell line.

These findings demonstrate that extensive on-target genomic alterations are not restricted to the particular PigA mouse ES-cell experiment. However, they do not establish that the same frequencies apply across different cell types or therapeutic editing conditions. 
Nature+1

2. Conclusions dependent on assumptions about sampling and allele recovery
Several conclusions require additional assumptions.

Generalization of deletion frequency

The 20.83% frequency observed in the 48-allele analysis cannot be assumed to represent all CRISPR-edited cells because the analysed population was selected for PigA deficiency.

Interpretation of non-contiguous lesions

The 17.29% frequency represents recovered alleles only. The true proportion among all attempted clone analyses cannot be established because eight alleles remained unresolved.

Conditional estimates for unresolved alleles

The estimates of 16.31% and 21.99% represent hypothetical lower and upper scenarios under the assumptions specified in Question 5.

They are not experimentally measured frequencies or formal statistical confidence limits.

Representativeness of the sampled alleles

The study examined selected clones and specific experimental conditions. It does not provide a complete probability-based sample of all possible editing outcomes.

Furthermore, the authors demonstrated substantial diversity between biological replicates in their deletion-fingerprint experiments, emphasizing the variability of editing outcomes.

Consequently, extrapolation to other loci, cell types, delivery methods or therapeutic protocols requires additional evidence.
3. Potential clinical risks requiring additional validation
The genomic alterations described by Kosicki et al. raise several potential concerns for therapeutic genome editing.
Potential risk	Biological consequence	Additional validation
Large deletions	Loss of functional genomic regions	Long-read sequencing and copy-number analysis
Disruption of neighbouring genes	Altered transcription or gene function	WGS and RNA sequencing
Inversions and translocations	Abnormal genomic architecture	Long-read sequencing and cytogenetics
Unexpected DNA insertions	Insertional disruption or altered regulation	Long-read sequencing and breakpoint analysis
Loss of tumour-suppressor function	Potential contribution to malignant transformation	Genomic and functional assays
Abnormal gene expression	Altered cellular phenotype	RNA sequencing and functional testing
Chromosomal instability	Potential long-term cellular consequences	Karyotyping and longitudinal genomic assessment
Importantly, these represent potential risks rather than demonstrated clinical outcomes of the study.

Their actual relevance depends on several factors, including:
- The therapeutic target and its genomic context.
- The type of cell being edited.
- The delivery system and duration of Cas9 activity.
- The frequency and nature of the induced DNA breaks.
- The DNA repair mechanisms of the target cells.
- The potential for altered cells to expand during subsequent culture or following transplantation.
For example, a deletion affecting a non-essential intergenic region may have different clinical consequences from a rearrangement disrupting a tumour-suppressor gene.

Therefore, the presence of genomic damage should be evaluated not only in terms of its frequency but also its molecular structure, functional consequences and potential impact on long-term cellular behaviour.
Overall conclusion
Kosicki et al. (2018) provide strong experimental evidence that conventional short-amplicon PCR and sequencing are insufficient as standalone methods for comprehensively evaluating genomic integrity following CRISPR–Cas9 editing.

Three findings are particularly important:

1. Large deletions: 10 of 48 recovered alleles (20.83%) in the exonic-guide experiment contained deletions larger than 250 bp.

2. Distal genomic alterations: 23 of 133 recovered alleles (17.29%) contained additional non-contiguous lesions, including 13 cases in which the only detected exonic lesion was located away from the cleavage-site lesion.

3. Incomplete allele recovery: Eight of 141 attempted allele characterizations (5.67%) could not be resolved using the exon-spanning PCR strategy, with additional diagnostic PCR suggesting potentially substantial structural alterations.

Together, these findings demonstrate that apparently correct local sequencing results cannot be interpreted as proof of genomic integrity.

For therapeutic genome editing, a comprehensive validation strategy should combine local deep sequencing with long-read sequencing, structural-variant analysis, copy-number assessment and, where appropriate, functional transcriptomic and cytogenetic analyses.

The key methodological lesson is that detecting the intended edit is not equivalent to demonstrating that the surrounding genome remains intact.
References
1. Kosicki, M., Tomberg, K. & Bradley, A. (2018). Repair of double-strand breaks induced by CRISPR–Cas9 leads to large deletions and complex rearrangements. Nature Biotechnology, 36, 765–771. Original publication. DOI: 10.1038/nbt.4192.

2. Supplementary Figures 1–7 and Supplementary Tables 1–6. Particularly Supplementary Figures 2 and 3 and Supplementary Tables 2, 3 and 4.

3. Wellcome Sanger Institute – Genome damage from CRISPR/Cas9 gene editing higher than thought. Additional discussion of the study's implications for therapeutic genome editing.

Final methodological qualification: The numerical results above distinguish the observed frequencies from conditional estimates. In particular, 20.83% and 17.29% must not be interpreted as directly comparable population-wide estimates. The former concerns large deletions in an exonic-guide-selected population, whereas the latter concerns additional non-contiguous lesions among a broader collection of successfully recovered alleles. This distinction is essential for a scientifically defensible interpretation of the publication.
