# Passage retrieval

The frozen analysis uses the v0.3 lexical matcher and streaming BM25. The bilingual lexicon operationalizes 36 retrieval concepts; a passage can receive multiple labels. These labels are not equivalent to validated PsyPer annotations.

The v0.4 and v0.5 work improves audit and sampling infrastructure without regenerating the frozen hit tables. BM25-only candidates are not validated positives.

See [concept mapping](psyper_vs_retrieval_concepts_v05.md), [v0.5 summary](lexical_retrieval_v05_report.md), [evidence audit](regex_evidence_audit_20261210.md) and [implementation](../src/retrieval/).
