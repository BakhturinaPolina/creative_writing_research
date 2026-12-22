# Narrative Perspective Atlas: evidence and reproducibility

The editorial atlas is available at [GitHub Pages](https://bakhturinapolina.github.io/creative_writing_research/docs/). Its frequency results trace to the November 2026 analysis (lexical retrieval v0.3, descriptive analysis v2). The v0.5 evaluation infrastructure and December strict/core/broad and regex audits did not rerun retrieval. The relationship estimates were supplied in the editorial atlas (reported seed: 20261207).

## Saved relationship estimates

The [aggregate tables](../reports/tables/atlas_relationships/) are deterministic exports of the data embedded in the editorial atlas, not newly computed estimates:

| File | Grain | Rows |
|---|---|---:|
| pair_estimates.csv | unordered pair × language | 1,260 |
| bilingual_differences.csv | unordered pair | 630 |
| higher_order_combinations.csv | saved combination of three or four concepts × language | 322 |

The atlas includes 36 concepts and 630 possible unordered pairs in each language. Concept IDs and definitions are in its embedded concept inventory. Empty CSV values represent undefined or unavailable quantities, not zero.

- `observed` / `books`: number of joint matching paragraphs / contributing books.
- `expected_adjusted`: expected joint count summed within book and paragraph-length strata; `adjusted_lift` = observed / expected. `lift_all` instead uses the eligible non-extreme language corpus as a uniform baseline; `lift_retrieved` restricts the baseline to retrieved paragraphs.
- `support_a`, `support_b`: respective single-concept paragraph counts. `conditional_a_given_b` and `conditional_b_given_a` use the corresponding denominators. `overlap_fraction` describes shared trigger evidence. `book_spearman` is correlation between book-level concept rate rankings.
- `q` is the adjusted test probability within a language; `robust_positive` is the atlas's saved positive-screen flag. `log2_adjusted_ci_low/high` and `log2_adjusted_lift` are on the log₂ scale.
- `std_lift` is the standardized lift under equal weights for the three book categories. In the bilingual table, `en`, `de` and `delta` are log₂ standardized lifts and English minus German. `ci_low/high` are pointwise book-resampling intervals on that difference scale; undefined estimates have no interval.
- Higher-order combinations retain their saved observed count, book count, expected count and lift. The concept list is serialized as JSON. These are exploratory overlaps, not separately tested higher-order effects.

The association analysis excludes 56 extreme-length paragraphs; its null universe contains 315,253 English and 42,616 German non-extreme paragraphs. The frequency analysis uses all eligible paragraphs. Frequency standardization uses the average of language-specific category word shares, whereas the association comparison assigns equal weight to all three categories.

The positive screen requires at least 10 joint paragraphs, five supporting books, expected overlap of at least one, adjusted lift > 1, BH q < .05, lower log₂ confidence limit > 0, and a known overlapping-trigger fraction ≤ .5. The bilingual support screen is distinct: at least 10 joint paragraphs in five books in each language and overlap fraction ≤ .5 in each language.

## Inspect and verify

From the repository root, using Python 3 and the standard library:

```bash
python3 scripts/portfolio/export_atlas_relationships.py --check
```

Without `--check`, the script regenerates the three CSVs directly from `docs/index.html`. The integrity checks validate pair coverage, screen counts, observed/expected arithmetic, and the saved comparison intervals. This establishes agreement with the saved atlas, not independent replication of the relationship modeling.

The original standalone script producing the adjusted and standardized estimates and their intervals was unavailable. The older [English pair counts](../reports/tables/02_concept_cooccurrence_pairs_en_no_extreme.csv) and [German pair counts](../reports/tables/02_concept_cooccurrence_pairs_de_no_extreme.csv) support checking observed overlap and support but do not reproduce the adjusted expectations. Full derivation and bootstrap reproduction remain outstanding.

## Evaluation sample

The independent evaluation frame contains 298,787 passages and excludes books used for lexicon development. The stratified sample contains 250 passages, 125 per language, including 60 non-retrieved passages. Labels are pending. Weighted estimates based on this design refer to the evaluation frame, not the complete unfiltered corpus. See [sampling metadata](../data/interim/retrieval/manual_eval_sample_prob_v05.meta.json).

For the corpus, retrieval and sensitivity-analysis lineage, see [analysis methodology](analysis_methodology_v2.md) and the [portfolio audit](portfolio-audit.md).
