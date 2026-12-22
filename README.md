# Narrative Perspective in English and German Creative Writing Manuals

This project studies how English- and German-language writing manuals explain narrative perspective to aspiring writers. It examines which aspects of perspective the manuals discuss, how they express those ideas in technical and practical language, and which concepts they teach together.

A manual can explain a narrative technique without naming it. Differences in terminology and book selection can therefore affect the comparison.

**[Open the interactive Narrative Perspective Atlas](https://bakhturinapolina.github.io/creative_writing_research/docs/)**

## Corpus and methods

Of 581 listed books, 509 have searchable text: 442 English (34.22 million eligible words) and 67 German (4.62 million eligible words). The collection includes practical fiction manuals, teaching and genre-specific guides, and a comparison group of theoretical and academic texts.

- **Corpus preparation:** catalogue records and curated bibliographies, main-text extraction, paragraph segmentation and shared eligibility rules.
- **Passage retrieval:** a bilingual dictionary of expressions and patterns covering 36 concepts, supplemented by BM25 ranking to find additional candidate passages.
- **Comparative analysis:** normalized frequencies, book-level coverage, tests of corpus composition and retrieval rules, and exploratory concept co-occurrence with adjustment for book and paragraph length.

## Research status

Corpus preparation, lexical retrieval and [descriptive analysis](notebooks/06_narrative_perspective_full_analysis.ipynb) are complete for the November 2026 snapshot. A stratified evaluation sample has been drawn (250 passages, including 60 non-retrieved). Human relevance judgments are still pending. Results refer to retrieval candidates, not validated concept annotations.

The interactive atlas presents the descriptive analysis and exploratory relationship estimates. The saved association tables can be inspected and checked against the atlas; the original script behind the adjusted relationship analysis is not available in the repository.

## Repository guide

- [Research design and methods](docs/README.md)
- [Data availability](data/README.md)
- [Analysis notebooks](notebooks/README.md)
- [Results and aggregate tables](reports/README.md)
- [Reproducibility and audit](docs/reproducibility.md)

## Data availability and citation

The public materials support inspection of the saved analysis and evidence-rule audits. Rerunning retrieval requires authorized access to the source texts. See [data retention](docs/data-retention.md) and [portfolio audit](docs/portfolio-audit.md) for limitations.

The [software license](LICENSE) does not grant rights to redistribute third-party book texts. Cite the software using [CITATION.cff](CITATION.cff).
