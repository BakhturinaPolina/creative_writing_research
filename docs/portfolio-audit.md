# Portfolio audit

## Scientific reconciliation

The v2 corpus overview records 503/442 listed/searchable English books and 78/67 German books (581/509 overall). Eligible words: 34,218,544 EN and 4,619,105 DE. Body words: 34,581,264 EN and 4,665,385 DE; these are distinct denominators. Contrast material represents 5.09% and 28.80% of eligible words respectively. Run metadata records 36 concepts, 8,321 lexical passages and 12,023 assignments. The v0.5 report documents a 250-passage evaluation sample, not completed human validation. v0.3 retrieval is frozen; v0.5 is evaluation infrastructure. The v2 run metadata records a dirty working tree, so the commit alone does not establish exact reproducibility. The 56 extreme passages include 7.81% of EN and 5.06% of DE eligible words; retain the S3 sensitivity analysis. These are cross-checks of saved tables, not independent reruns.

## Public material review

Headers of manual evaluation CSVs, German review CSVs, the EN passage manifest and extreme-passage table were inspected. No dedicated full-text column was found. Reviewer notes, reviewer identifiers, matched terms, HTML embedded data and notebook outputs still need content-level review. The sample_words field in review_unlisted.csv is numeric in the inspected rows. Do not remove analytical inputs solely by filename. Full texts and text sidecars must remain local; no redistribution permission is inferred. History is unchanged.

## Automated checks

The portfolio workflow checks Python syntax, notebook JSON and common credential/privacy patterns without printing matched values, and runs the regex audit unit test. Pattern matches are not legal findings; binary files and Git history are not scanned. CI execution remains to be verified. No statistical outputs or HTML atlas were modified.
