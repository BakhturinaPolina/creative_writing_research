# Narrative Perspective in English and German Creative Writing Manuals

*Polina Bakhturina · Research in progress*

**Do English and German manuals teach perspective differently, or do we find it differently?**

A manual can explain who sees an event without using the term *focalization*. A search for technical terms alone can therefore miss practical advice. This project compares the language of writing instruction and measures how much the comparison depends on the books and expressions included.

[Study methods](docs/analysis_methodology_v2.md) · [Analysis notebook](notebooks/06_narrative_perspective_full_analysis.ipynb) · [Bilingual dictionary](config/pov_lexicon_psyper_en_de_v0.3.yml) · [Evidence audit](docs/regex_evidence_audit_20261210.md)

## What the search found

The dictionary covers 36 concepts. A paragraph can match several concepts, so the table counts each retrieved paragraph once.

| Collection | Searchable books | Searchable words | Retrieved paragraphs | Per 10,000 words |
|---|---:|---:|---:|---:|
| English | 442 | 34,218,544 | 7,380 | 2.16 |
| German | 67 | 4,619,105 | 941 | 2.04 |

The overall rates are close. The evidence behind them differs. When we count only paragraphs with a retained strong academic term, **43%** of English matches and **69%** of German matches remain. This retrospective filter shows how strongly the comparison depends on vocabulary. Human review is still needed to establish which passages actually teach each concept.

[Corpus counts](reports/tables/02_corpus_overview.csv) · [Retrieval coverage](reports/tables/02_retrieval_coverage.csv) · [Filter definitions](docs/strict_broad_retrieval_audit_20261210.md) · [Filter counts](reports/tables/strict_broad_audit/strict_broad_proxy_summary.csv)

## How to interpret the comparison

**Which books contribute most?** Fiction manuals account for 65.5% of searchable English words and 45.8% of German words. The [composition table](reports/tables/02_corpus_composition_by_group.csv) shows the mix of book types. The [standardized rates](reports/tables/02_standardized_frequencies.csv) give each category the same weight across languages.

**Which concepts appear together?** After excluding unusually long passages, first- and third-person terms occur together in 859 English paragraphs across 216 books. In 39 of those paragraphs the matching spans overlap. The [pair table](reports/tables/02_concept_cooccurrence_pairs_en_no_extreme.csv) distinguishes shared wording from separate cues. Whether a manual explicitly compares the two perspectives requires reading the passage.

## From books to evidence

1. [Corpus preparation](src/fulltext/README.md) extracts and cleans the main text. The [coverage audit](docs/corpus_coverage_audit.md) documents exclusions. Paragraphs need at least 40 characters. Books without matches remain in the denominator.
2. [Retrieval](src/retrieval/README.md) combines dictionary search with a separate BM25 ranking. The counts above use the frozen v0.3 lexical results from 22 November 2026. The [v0.5 evaluation design](docs/lexical_retrieval_v05_report.md) uses those same results.
3. [Analysis](src/analysis/README.md) compares frequencies, dispersion and co-occurrence. [Sensitivity analyses](reports/tables/02_sensitivity_analysis.csv) show how results change with different inclusion rules.

## Reproduce the evidence audit

From the repository root, run these commands with Python 3. They use the standard library and the tracked assignment tables. Both scripts check the input hashes and write aggregate CSVs to [the audit directory](reports/tables/strict_broad_audit/).

```bash
python3 -m unittest discover -s tests/retrieval -p 'test_regex_evidence_audit.py'
python3 -m src.analysis.strict_broad_proxy
python3 -m src.analysis.regex_evidence_audit
```

For the wider analysis, see the [environment requirements](requirements.txt) and [regeneration steps](docs/analysis_methodology_v2.md#regenerate). Rebuilding the corpus from scratch requires the original books and working bibliographies, which are outside this checkout.
