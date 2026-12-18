# Documentation QA v1

### Origin and intended use

This small English benchmark measures answer quality, evidence retrieval and citation placement under a fixed reading budget. It covers ten scikit-learn 1.6.1 user guide files at [the pinned revision](https://github.com/scikit-learn/scikit-learn/tree/f159b78dc59f250cdde8fe391a21f0bc871960ad/doc). See the [manifest](pilots/sklearn-v1/manifest.json) for file paths, hashes and source URLs and [COPYING](pilots/sklearn-v1/raw/COPYING) for the retained BSD-3-Clause license. The self-contained replay reproduces excerpts of this snapshot and is distributed with that license. External retrieval assets are obtained separately via [prepare_assets.py](prepare_assets.py).

### Construction, provenance and scope

* Ten source files yield 427 passages with 32-line windows and stride 24. Numbered excerpts map back to revision, file and original line interval. Adjacent windows may overlap.
* Codex assisted in authoring and checking questions, reference answers and evidence. Eight development cases are separate from 60 test cases. The [freeze record](evaluation/v1/freeze.json) is dated 2026-11-19 UTC. Only the question is provided to the live system. IDs, evidence keys, reference answers and case types stay outside the generation prompts.
* The 24 S cases concern one section. The 24 M cases need multiple sections, sometimes within a file. These 48 questions contain 76 required facts. A fact is covered if a returned passage contains a complete acceptable interval. The 12 U cases require abstention because essential information is unavailable. Related passages for U cases do not supply missing facts.
* Running `python3 verify_suite.py` checks all 88 source annotations, URLs, the frozen input hashes and the development split. No annotated test interval intersects a development target interval. There are no exact duplicate case-folded questions. Maximum character similarity (Python SequenceMatcher) is 0.539 between test and development and 0.460 within test. This check does not exclude topic overlap, shared retrieval windows or pretraining exposure.

### Evaluation history and limitations

The baseline was known before designing paired planner comparisons. A partial first rewrite run was withdrawn for a development-format problem before inspection of test results. The v1 charges remain in the ledger. Results use the v2 planner study. Retaining sparse retrieval after the fusion study was informed by these data. Later diagnostic replays are exploratory. The second set of 24 plans concerns the same questions. Public model calls used temperature zero and no user-supplied model seed.

The [December 18 evaluation](scoring/README.md) adds whole-answer grades for the edited pipeline and local attribution scores for the four earlier configurations. The original 60 questions, answer text, excerpts and model outputs were frozen throughout. On M02 and M14 both split retrieval variants produced empty drafts. Each counts as a QA and G failure and contributes zero statements to Cite.

The model judge may accept unsupported answers. M09 is a documented failure. The mechanical interval test can miss equivalent sources, as in M21. The test set has a designed question mix and cannot estimate real usage or independent human accuracy. A masked sample generator is included for future validation. No independent human agreement is claimed.

See [the protocol](evaluation/v1/protocol.md), [query controls](runs/query-study-v2/protocol.md) and [the paired cases](runs/query-study-v2/paired-results.json). The logs contain generated answers, including errors. Refer to the versioned sources before applying any advice.
