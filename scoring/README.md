# Scoring the six frozen pipelines

On 18 December 2026 we completed the missing evaluations without regenerating the November answers or changing retrieval, drafts, citation labels or online times. [Per-question records](per_question.csv) include all 360 question and configuration pairs. Each configuration uses the same 24 single-section, 24 cross-section and 12 unanswerable cases.

## Whole-answer grades

The final two rows differ only in citations. Stripping the labels preserves every answer body byte for byte. The November reviewer grade remains valid when the entire judge input is identical (47 cases). We graded the other 13 with the same DeepSeek V4 Pro rubric, reference facts and ordered excerpts. [The before/after file](qa_checked.json) records the actual judgments and receipt identifiers. [The paired check](verification.json) records zero changes for QA and G, including zero regressions. A failure to complete a response counts as a failure for both metrics.

## Local attribution

We hid the inline citation IDs, supplied the question, ordered excerpts and claim units, and asked the judge which source sets support each unit. The original citation boundaries can influence segmentation. Cases with identical blinded inputs use the same reference. The first four rows required 174 distinct new inputs, some split into batches. The original audit for the reviewed text supplies the references for both assignments in the last two rows.

The scorer counts a statement as correct if the labels include one sufficient set and no irrelevant label. A statement without labels may share a nearby citation only if the reference explicitly permits it. Other supportable units count as missing or wrong. Statements with insufficient evidence and exempt fragments are reported separately. Cite pools correct units over all supportable units in a configuration. Empty answers contribute zero units. These denominators describe different generated claims. Only the last pair supports a fixed-text comparison.

The original splitter encountered a double-backtick quotation in rewrite S14. The replay protects those delimiters during segmentation, restores the text and verifies label positions. Schema-invalid replies trigger a retry, smaller groups or an explicit reminder of allowed fields and types. The first valid response is retained. This is automated grading. See the [November analysis](../runs/citation-v2/report.md) for S07 and limitations.

## Reproduction

From the repository root, run `python3 scoring/verify.py` for a standard-library check of statements, totals and timings. After environment and asset setup, `python verify_release.py` performs the full replay in temporary copies with network access blocked. It runs the following scoring steps inside those copies.

```sh
python scoring/audit.py all
python scoring/audit.py summary
python scoring/verify.py
```

The first step reconstructs payloads and matches saved responses by hash. The second verifies [metrics.csv](metrics.csv), [poster_table.csv](poster_table.csv), timing receipts and the [budget](budget.json). The third checks local verdicts from the [unit references](cite_checked.json). The full verifier compares regenerated files to the release. Historical responses are in [receipts](receipts). Only explicit online collection mode can make new judge calls.

The supplemental ledger includes 356 responses with usage and two conservative reservations without usage. The upper estimate is CNY 6.98 for follow-up grading and CNY 24.44 including the earlier study. Fees for evaluation stay outside the online cost column. The same model fingerprint was returned for both evaluation dates. No human agreement score is available.
