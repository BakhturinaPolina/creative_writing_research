# Narrative Perspective in English and German Creative Writing Manuals

*Bilingual corpus analysis and computational narratology · Research in progress*

**How do writing manuals teach writers to construct narrative perspective?**

Writing manuals can explain narrative techniques without naming them explicitly. This project investigates how such techniques are expressed in English and German, using a bilingual corpus and a modular passage retrieval and analysis pipeline.

[Research design](docs/research-design.md) · [Methods](docs/analysis_methodology_v2.md) · [Validation](docs/validation.md) · [Documentation](docs/README.md)

## Research questions

- Which aspects of narrative perspective are emphasized in each language?
- How are concepts expressed through theoretical terminology and practical instructions?
- Which concepts occur together, and how sensitive are language comparisons to corpus composition and retrieval rules?

## Corpus and methods

The November 2026 snapshot contains 509 searchable books (442 English, 67 German), including fiction manuals, pedagogical and genre-specific guides, and theoretical comparison material.

1. **Corpus construction:** bibliographic discovery, deduplication, text extraction, paragraph segmentation and quality control.
2. **Concept operationalization:** bilingual lexicon covering 36 retrieval concepts, with explicit term and pattern provenance.
3. **Passage retrieval:** lexical and regular-expression matching, compared with a separate BM25 ranking.
4. **Comparative analysis:** rates per 10,000 searchable words, book-level prevalence, co-occurrence, category standardization and sensitivity analysis.
5. **Evaluation:** evidence audits, stratified probability sampling and book-level bootstrap intervals. Human relevance annotation remains pending.

## Research framework

![Corpus construction, retrieval, analysis and evaluation](docs/figures/framework.svg)

## Current status

| Component | Implementation |
|---|---|
| Corpus construction | [Catalogue](src/catalogue/), [preprocessing](src/fulltext/) |
| Bilingual retrieval | [Lexicon](config/pov_lexicon_psyper_en_de_v0.3.yml), [retrieval modules](src/retrieval/) |
| Comparative analysis | [Analysis notebook](notebooks/06_narrative_perspective_full_analysis.ipynb), [tables](reports/tables/) |
| Evaluation | [Validation design](docs/validation.md), [tests](tests/) |

The current counts describe candidate passages, not validated narratological annotations. Precision and recall have not yet been established. Corpus composition and lexical coverage limit cross-language interpretation.

## Explore and reproduce

[Documentation by topic](docs/README.md) · [Data guide](data/README.md) · [Results guide](reports/README.md) · [Reproduction instructions](docs/reproducibility.md)

Selected evidence audits run without the original books. Full retrieval requires authorized access to the source texts. The repository is not a distribution channel for copyrighted books.
