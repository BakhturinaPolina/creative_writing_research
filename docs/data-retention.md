# Data retention and local outputs

The four legacy BM25 alias files (EN/DE CSV and metadata) were removed from the tracked tree because their Git blob hashes exactly matched the corresponding `pov_baseline_c_bm25_{lang}` files. The canonical files remain tracked. The legacy BM25 writer can regenerate the aliases; alternatively copy the canonical files to the old names if a historical workflow requires them.

The v0.3 retrieval outputs, corpus manifests, v0.5 evaluation frame and historical v0.2 baselines remain tracked. The inventory explicitly references the historical baselines; removing them without a tested replacement would break provenance or analysis. Raw source texts, text-bearing sidecars and local review exports must remain local.

This cleanup is not a full copyright or privacy audit. Tracked metadata, matched spans, notebook outputs and historical commits still require review. Git history was not rewritten. Ignore rules do not retroactively remove tracked files.

Before further pruning, run the analysis and retrieval tests against a fresh clone and verify all documented commands and input hashes.
