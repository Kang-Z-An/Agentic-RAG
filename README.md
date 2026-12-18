# Five Passages for Two Questions

**MDS5110 Natural Language Processing · CUHK-Shenzhen · Fall 2026 · Track D10 · Zhikang An**

Can a documentation QA system find both facts in a compound question when the answer model can see only five passages? On the 24 cross-section questions, a whole-question rewrite retrieved all designated evidence for **6/24** and passed strict QA for **10/24**. Query decomposition retrieved all evidence for **11/24** and passed for **17/24**. Both planners used one model call. Their median times across all 60 questions were 2.33 and 2.38 seconds.

Open [the offline replay](docs/index.html) locally in a browser after downloading the repository. Select any of 60 questions and compare six configurations side by side. The M03 button opens the success case, M09 shows the grader issue, M02 shows a recovery and M13 a fusion regression. Click a source label to read the numbered lines. The page is standalone. There is no API call.

## Reproduce the main table

From this directory, run the following with Python 3. The table check uses the standard library, the per-question outcomes and the saved request receipts. It works offline and prints the six rows of the paper's Table 1.

```sh
python3 results_table.py --check
```

The command recomputes Table 1 from per-question judgments, statement references and timed receipts. It checks [ablation.csv](ablation.csv), [span_flow.csv](span_flow.csv) and the [scoring summary](scoring/metrics.csv). The six rows use exactly the same 60 questions. All columns include the December 18 scoring update.

| Pipeline | QA / 60 | G / 60 | Cite | M-QA / 24 | p50 / p95 (s) |
|---|---:|---:|---:|---:|---:|
| Direct BM25 | 44 | 57 | 192/292 (65.8%) | 10 | 1.43 / 2.71 |
| Whole rewrite | 45 | 54 | 192/296 (64.9%) | 10 | 2.33 / 3.59 |
| Split BM25 | 52 | 55 | 188/275 (68.4%) | 17 | 2.38 / 3.34 |
| Split + fusion | 50 | 57 | 173/265 (65.3%) | 15 | 2.19 / 3.33 |
| Split + review | 54 | 56 | 194/280 (69.3%) | 18 | 3.10 / 5.57 |
| Review + citation edit | 54 | 56 | 208/280 (74.3%) | 18 | 3.96 / 6.52 |

Strict QA requires supported, complete and accurate answers or a valid abstention. Groundedness (G) checks whether the claims made have support. Cite is the proportion of supportable statements that are correctly attributed. Only the last two rows share fixed wording, evidence and local judgments. Editing labels improves Cite by 5.0 percentage points with no individual QA or G changes. The [source review](runs/citation-v2/report.md) questions one apparent correction. M-QA is strict QA on the 24 cross-section questions. M-span and M-cite measure full reference intervals in supplied or cited excerpts. A cited interval can appear far from the claim it supports.

The [December audit](scoring/README.md) explains input reuse, format retries and costs. For the complete [360-case breakdown](scoring/per_question.csv) and a second independent implementation of the citation rule, run `python3 scoring/verify.py` offline with the standard library.

## Verify the complete experiment and replay one answer

Verified with CPython 3.13.13 on macOS with Apple M5 CPU. Use macOS or Linux with Python's SQLite FTS5 extension, a POSIX shell and the three pinned packages in [requirements.txt](requirements.txt). Retrieval runs on CPU. Setup fetches two tokenizers and static retrieval weights from pinned public Hugging Face revisions and verifies SHA-256. The subsequent verification and trace replay use the saved model responses and require no API key. The fixed Python dependency versions are in requirements.txt.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python prepare_assets.py
python verify_release.py
python pipeline.py --case M03
```

The verifier runs 13 checks in temporary copies and blocks network connections during each check. It verifies the test-set seal, regenerates and checks the query, fusion, review and citation analyses, matches the ordered API payloads for all 60 selected-pipeline runs, and replays the supplemental judge requests before comparing all regenerated tables and per-question grades byte for byte. M03 prints the final answer and the five-or-fewer versioned evidence links. To replay just the sparse pipeline on a new installation, fetch its tokenizer with `python prepare_assets.py --bm25-only`.

## Extra checks and provenance

The [data card](DATA_CARD.md) reports authorship, licensing, overlap checks and evaluation history. All post-hoc checks keep the historical traces intact. After setup, these commands run locally.

~~~sh
python diagnostics.py --check
python span_flow.py --check
python replay.py --check
~~~

- [diagnostics.json](diagnostics.json) contains the per-case controls in Table 2, including saved document URLs and 100 draws. Pooling the same terms in one BM25 ranking covers 5 questions, against 11 with separate lists. Repeat plans yield 8 and 12. Swapping the quotas gives 8 and 11. Python seeds 0 through 99 vary the assignment of the fifth slot per question. The two temperature-zero model runs are repeated requests without explicit decoding seeds. The pooled and swapped controls have no new model scores.
- The [span check](span_flow.py) verifies evidence for every fact and gives strict QA by stratum. For split BM25, 11 complete M contexts become 9 complete cited sets. Review recovers M02. After citation editing, 10 sets still meet this interval criterion. [Table 3 source counts](runs/citation-v2/summary.json) are under the origins key.
- [replay.py](replay.py) checks 60 cases, maps excerpts to their exact source lines, and regenerates the interactive page if run without the check flag. The automatic grader credited M09 despite missing line 177. The leave-one-out diagnostic omits that question only in a separate sensitivity calculation. All main results preserve the recorded grades.
- For an optional new independent review, run `python3 blind_audit.py --prepare ../review`. Give only the generated packet and empty CSV to a reviewer unfamiliar with the results. The fixed sample of 12 cross-section questions uses seed 20261214, with both planners and shuffled, masked responses. After a person scores all 24 answers, `python3 blind_audit.py --score ../review/grades.csv` computes agreement and flags disagreements. No human ratings are included.

## What to inspect

| Material | Entry point |
|---|---|
| Ten scikit-learn 1.6.1 documents, eight development questions and document hashes | [Corpus manifest](pilots/sklearn-v1/manifest.json) and [development set](pilots/sklearn-v1/development.json) |
| Sixty frozen questions, reference facts, acceptable source lines and checksums | [Questions](evaluation/v1/questions.json), [references](evaluation/v1/gold.json), [freeze manifest](evaluation/v1/freeze.json) |
| Direct BM25, whole-question rewriting and query decomposition | [Query experiment](query_study.py) and [paired outcomes](runs/query-study-v2/paired-results.json) |
| BM25 plus dense retrieval with reciprocal rank fusion | [Fusion experiment](fusion_study.py) and [per-question changes](runs/fusion-v1/pairs.json) |
| Draft critic, repair decision and source checks | [Review experiment](review_study.py) and [reviewed cases](runs/review-v1/cases.md) |
| Body-preserving citation edits and blinded attribution scoring | [Citation experiment](citation_study.py) and [citation analysis](runs/citation-v2/report.md) |
| Integrated question-to-cited-answer path | [pipeline.py](pipeline.py) |

The 60 primary questions comprise 24 single-section, 24 cross-section and 12 unanswerable questions. The repeat uses the same 24 cross-section questions. The reader receives at most five passages and 3,000 evidence tokens. The gold-span metric checks that each required fact has at least one annotated span completely inside a retrieved passage. Strict QA additionally requires a complete, accurate and supported answer or an appropriate abstention. Its grader was a separate model call in the same model family. Independent human blind grades are unavailable.

## Model versions and optional new questions

The November 19, 2026 UTC API receipts record `deepseek-flash` (fingerprint `bc19ba97cbe016479903222bb1578db6`) for planning, writing, review and citation editing, and `deepseek-v4-pro` (fingerprint `d400d062347a13495558bb956f2a0a0c`) for blinded evaluation. Temperature was zero and thinking was disabled. Per-call payloads, finish reasons, usage, timing and fingerprints are archived in the run directories. Where requests returned no usage, the ledger keeps a conservative reservation. The November upper estimate was CNY 17.46, including CNY 5.58 reserved for rejected requests. On December 18, the same Pro fingerprint graded archived outputs. The [combined ledger](scoring/budget.json) estimates CNY 6.98 for this follow-up and CNY 24.44 cumulatively, including all reserves. These upper bounds differ from a billing statement. Table 1 reports each configuration's online cost for 60 questions. It excludes offline grading and setup.

For a fresh model answer after setup, supply your own `DEEPSEEK_API_KEY` in the environment, then run the command below. This mode sends your question and retrieved public documentation to DeepSeek and may incur charges. It stores receipts under the Git-ignored `.live-runs/` directory and deducts the archived CNY 24.44 and local runs from the CNY 30 study cap, using the recorded tariff. The locked November study scripts retain their original CNY 20 checks. For reproduction use the offline commands above. Provider model availability, prices and generated answers may change.

```sh
python pipeline.py --question "For stacking, what must the cross-validation splitter guarantee and what does the final estimator consume?"
```

The [scikit-learn documentation snapshot](pilots/sklearn-v1/raw) retains its original [BSD-3-Clause license](pilots/sklearn-v1/raw/COPYING). The pinned tokenizer and retriever assets remain on their respective model hosts. This work was prepared for the CUHK-Shenzhen MDS5110 final project.
