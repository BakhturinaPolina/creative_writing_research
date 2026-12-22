# Portfolio audit

## Scientific reconciliation

The v2 corpus overview records 503/442 listed/searchable English books and 78/67 German books (581/509 overall). Eligible words: 34,218,544 EN and 4,619,105 DE. Body words: 34,581,264 EN and 4,665,385 DE; these are distinct denominators. Contrast material represents 5.09% and 28.80% of eligible words respectively. Run metadata records 36 concepts, 8,321 lexical passages and 12,023 assignments. The v0.5 report documents a 250-passage evaluation sample, not completed human validation. v0.3 retrieval is frozen; v0.5 is evaluation infrastructure. The v2 run metadata records a dirty working tree, so the commit alone does not establish exact reproducibility. The 56 extreme passages include 7.81% of EN and 5.06% of DE eligible words; retain the S3 sensitivity analysis. These are cross-checks of saved tables, not independent reruns.

## Public material review

Headers of manual evaluation CSVs, German review CSVs, the EN passage manifest and extreme-passage table were inspected. No dedicated full-text column was found. Reviewer notes, reviewer identifiers, matched terms, HTML embedded data and notebook outputs still need content-level review. The sample_words field in review_unlisted.csv is numeric in the inspected rows. Do not remove analytical inputs solely by filename. Full texts and text sidecars must remain local; no redistribution permission is inferred. History is unchanged.

## Automated checks

The portfolio workflow checks Python syntax, notebook JSON and common credential/privacy patterns without printing matched values, and runs the regex audit unit test. Pattern matches are not legal findings; binary files and Git history are not scanned. CI execution remains to be verified. No statistical outputs or HTML atlas were modified.

## Follow-up audit

CI run 50895518691 passed, including four unit tests. Warnings included three email-bearing files, three notebooks with outputs and local paths in metadata and historical exports. No credential pattern triggered a failure. Six targeted metadata files were reviewed for home-directory paths; matching usernames were replaced with REDACTED where present. Four exact BM25 aliases were removed after Git blob equality checks; canonical files remain. Legacy consumers of alias paths may require migration. Historical HTML and notebooks remain unchanged pending content review.

The strict/core/broad table confirms EN unique passage counts 3193/6008/7380. These are nested lexical proxies, not validated precision levels. The family frequency table uses deduplicated passages per family; e.g. 5178 / 34218544 * 10000 = 1.5132 for English perspective/person. The pair table reports raw co-occurrence, support, Jaccard and conditional rates, not adjusted expected counts; do not conflate these with adjusted analyses. Full graph and bootstrap verification remains outstanding.

## Portfolio documentation integration

New documentation and framework files from portfolio-review were integrated without replacing current main files. Historical copies are retained at original paths to avoid breaking references. Citation metadata identifies the repository maintainer; project-wide contributor and funding attribution remains subject to confirmation. Existing license retained. Atlas unchanged. This is a selective integration, not a branch merge.

## Editorial atlas release — 22 December 2026

The supplied December atlas was edited for clarity without changing its embedded data: the overview and conclusion were added, the review inventory and executed retrieval were distinguished, the evaluation sample description was reconciled (250 passages including 60 non-retrieved), and the simplified reading view folds additional intermediate analyses. The adjusted association estimates were exported from the embedded aggregate data into three CSVs with a deterministic standard-library exporter and consistency checks. See [Atlas evidence](atlas-evidence.md). These exports do not regenerate the original association estimates. The older privacy, rights, contributor attribution and historical-input caveats remain open. No source texts, notebook outputs, historical files or Git history were removed or replaced.

## Targeted follow-up disclosure check — 22 December 2026

In addition to the prior checks, 14 selected public files were inspected in full for common credential, email and home-directory path patterns; two large CSVs were inspected at header/first-row level. The sample covered evaluation/review tables, corpus manifests, QC notes, notebooks 04–06 and HTML editions 01–02. No credential pattern was detected in the inspected material. In the 78-row German v0.5 audit review table, reviewer ID, date and human notes fields were empty. One home-directory path in the saved output of notebook 05 and the equivalent HTML edition 01 was replaced with the repository-relative figures directory. A third-party library author's email in edition 02 was part of its retained license notice. The new atlas itself has no detected credential, email or home-directory path patterns; its embedded data contain saved aggregate results and dictionary entries, not the book texts.

This is a targeted disclosure-pattern review, not a full copyright audit or a scan of all blobs, binary content or historical commits. The underlying data, analysis inputs, estimates and Git history are unchanged. Rights and attribution still need project-level confirmation.
