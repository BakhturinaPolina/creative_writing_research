# Narrative Perspective in English and German Creative Writing Manuals

This project studies how English- and German-language writing manuals explain narrative perspective to aspiring writers. It examines which aspects of perspective the manuals discuss, how they express those ideas in technical and practical language, and which concepts they teach together.

The main methodological challenge is that a manual can explain a narrative technique without naming it. Differences in terminology and in the types of books available in each language can therefore affect the comparison. The repository provides a bilingual corpus analysis pipeline for examining both sources of variation.

## Corpus and methods

Of 581 listed books, 509 have searchable text: 442 English (34.22 million eligible words) and 67 German (4.62 million eligible words). It includes practical fiction manuals, teaching and genre-specific guides, and a comparison group of theoretical and academic texts.

**Corpus preparation.** The pipeline combines catalogue records and curated bibliographies, extracts the main text from digital books and splits it into paragraphs. Both languages use the same eligibility rules. The analysis retains books with no matches when calculating corpus frequencies.

**Passage retrieval.** A bilingual dictionary covers 36 concepts, including grammatical person, narrator participation and focalization. The search uses terms and patterns to identify candidate paragraphs. A separate BM25 ranking retrieves passages for comparison with the dictionary results. One paragraph can receive several concept labels.

**Comparative analysis.** The analysis measures how often each concept occurs per 10,000 searchable words, how widely it appears across books and which concepts occur in the same paragraph. It also compares the collections under a common mix of book types and checks how the results change when the search criteria are narrowed.

## Research status

Corpus preparation, lexical retrieval and the [descriptive analysis](notebooks/06_narrative_perspective_full_analysis.ipynb) are complete for the November 2026 snapshot. Human review is needed to establish how often retrieved passages actually teach a concept and how much relevant material the search misses. The current counts describe candidate passages.

## Reproduce the dictionary audit

The audit checks which terms and patterns account for the retained matches. It runs on the published assignment tables without access to the books. From the repository root, use Python 3 with the standard library.

```bash
python3 -m unittest discover -s tests/retrieval -p 'test_regex_evidence_audit.py'
python3 -m src.analysis.strict_broad_proxy
python3 -m src.analysis.regex_evidence_audit
```

The scripts verify the input hashes and write seven CSV tables to `reports/tables/strict_broad_audit/`. They examine matches already found by the original search. Running retrieval again requires the source texts, which are excluded from the repository. The [methods](docs/analysis_methodology_v2.md) describe the corpus snapshot, frequency calculations and sensitivity analyses.

## Public materials and audit

See the [portfolio audit](docs/portfolio-audit.md) for denominator checks, release limitations and automated checks.

## Repository guide

- [Research design and methods](docs/README.md)
- [Data availability](data/README.md)
- [Analysis notebooks](notebooks/README.md)
- [Reports and tables](reports/README.md)
- [Development history](archive/development/README.md)

![Research framework](docs/figures/framework.svg)

## Rights and citation

See [LICENSE](LICENSE) for its stated scope. No license to redistribute third-party book texts is granted. Cite the repository using [CITATION.cff](CITATION.cff). Funding identifiers and contributor attribution require confirmation before release.
