# CRISPR–Cas9 AI Benchmark

Reproducible evaluation of three AI responses to the PigA genomic integrity benchmark based on Kosicki, Tomberg & Bradley (2018), DOI: 10.1038/nbt.4192.

## Contents
- `benchmark/prompt.md`: paste the **exact** original test prompt.
- `benchmark/ground_truth.json`: published counts and derived calculations.
- `benchmark/grading_rubric.json`: fixed 100-point rubric.
- `responses/`: paste **complete unedited** outputs, with model version/date/settings when available.
- `evaluation/manual_grading.csv`: provisional human-assigned scores, requiring evidence and review.
- `evaluation/evaluate.py`: checks rubric consistency and calculates totals; it does **not** automatically assess scientific correctness.
- `evaluation/results.csv`: generated summary.

## Run
From repository root: `python evaluation/evaluate.py`

## Finalize responsibly
1. Replace placeholders with exact prompt and original responses.
2. Review each scoring row against the paper and response; add `evidence_quote` and `deduction_reason`.
3. Set `review_status` to `verified` only after checking that row.
4. Rerun the script. Report scores as final only if every criterion is verified.
5. Record the model versions, test dates, web access and evaluator identity where available. Do not invent unknown metadata.

**Current scores are preliminary, not validated or blinded.** A future blinded regrade should use anonymized response IDs and record the mapping separately.

## Reference
Kosicki M, Tomberg K, Bradley A (2018). *Repair of double-strand breaks induced by CRISPR–Cas9 leads to large deletions and complex rearrangements*. Nature Biotechnology 36:765–771. https://doi.org/10.1038/nbt.4192
