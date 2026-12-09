# Strict / core / broad retrieval: methodological audit checkpoint

2026-12-10 · source snapshot: corpus_snapshot_analysis_v1_candidate_20261122 · source tree d6bc010c5707176aeab81c89ad649d9442b6b83c

## Status and scope

This is a retrospective **retained-evidence proxy**, not an independent strict retrieval run or relevance evaluation. It reads the frozen Baseline B v0.3 lexical assignment CSVs (lexicon 0.3-draft); v0.5 is the provenance/audit/evaluation framework, not a new executed lexical baseline. No corpus, dictionary, earlier results, or HTML files are modified. The repository is public; this checkpoint exports aggregate counts and code only.

The two original assignment exports were read in full, checked for unique (passage_id, retrieval_concept_id), and reconciled with the frozen metadata: 10,643 EN and 1,380 DE assignments; 7,380 EN and 941 DE distinct passages. Source Git blob IDs are pinned in the accompanying Python script. Counts were computed from the actual CSVs using a connector-side parser; the Python equivalent has not yet been executed against the local repository checkout.

## Operational definitions

* **Strict proxy:** a retained span with vocab_origin=academic and tier academic_high/strong_academic; exclude weak general POV surfaces (point of view, pov, povs, viewpoint, viewpoints).
* **Core proxy:** strict proxy OR any retained non-weak strong-tier span (including strong craft and paraphrase) OR a concept-specific regex span other than general_pov.
* **Broad frozen:** all accepted v0.3 lexical assignments, including contextual gate routes.
* These are nested filters of already accepted assignments. Dedupe and prefilter decisions in the broad pipeline may have removed evidence; regex evidence may be exported even when it did not survive the high-evidence deduplication. Consequently the proxies are not equivalent to rerunning the actual candidate gate under restricted dictionaries. They do not measure precision, recall, semantic relevance, or the superiority of one method. Strict proxy is a diagnostic of retained strong academic-origin evidence, not an expert-approved minimal vocabulary.

## Results

| Language | Mode | Assignments | Unique passages | Books with hits |
|---|---|---:|---:|---:|
| EN | Strict proxy | 3,944 | 3,193 | 306 |
| EN | Core proxy | 8,588 | 6,008 | 390 |
| EN | Broad frozen | 10,643 | 7,380 | 407 |
| DE | Strict proxy | 859 | 646 | 59 |
| DE | Core proxy | 1,298 | 904 | 67 |
| DE | Broad frozen | 1,380 | 941 | 67 |

Broad-only relative to strict proxy: 4,187 EN and 295 DE passages (56.7% and 31.3% of broad pools); these are candidate differences, not missed relevant passages. Core-to-broad adds 1,372 EN and 37 DE unique passages. The strict/core contrast includes regex evidence, not just extra vocabulary. Among broad assignments, 4,370 EN and 393 DE have a retained concept-specific regex but no retained non-weak strong lexical span.

The original selection_rule is not itself a strictness label. In particular strong_high_or_concept_regex combines academic and regex routes; strong_craft takes precedence even if academic evidence is also present. The separate selection-rule table therefore reports the original gate's recorded decision, not a partition into strict/core/broad.

## Interpretation for the report

Some contrasts depend strongly on the retrieval definition. German zero focalization drops from 133 broad assignments to 5 strict-proxy assignments; English drops from 1,016 to 40. English perspective_general drops from 1,267 to 77; German from 218 to 197. German narratorial stance drops from 103 to 7, English from 16 to 4. These examples justify investigating which expressions and rules supply evidence before interpreting cross-language differences. They do not establish that the wider expressions are invalid or that the stricter ones are always relevant.

The research object is discourse about narrative perspective in writing manuals, not classification of fictional texts into narratological categories. Academic vocabulary alone may omit pedagogical instructions, craft expressions and functional paraphrases. The broad dictionary is therefore a retrieval hypothesis, not a list of synonyms or a validated conceptual ontology. The 36 retrieval concepts are project-specific, and related PsyPer tags are not validated equivalences.

## Next gate: independent comparison

1. Freeze the same eligible passage universe, concept inventory, matching normalization, book IDs, exclusions, lexicon/regex hashes and code commit. Document the expert-reviewed strict term list and approve the bilingual mapping before evaluation. Keep strict, core and broad definitions separate from the historical v0.2/v0.3 comparison.
2. Run strict, core and broad separately on the same passages, reapplying matching and gate logic. Export complete assignment membership and spans under new stems; test nesting rather than assume it. Compare counts, unique passages, book coverage, rates per 10,000 eligible words, group composition, and pair associations with the same extreme-passage policy.
3. Sample independently from mutually exclusive passage-level membership strata (strict/core/broad disagreement and non-retrieved), separately by language; include strict-only if non-nested. Keep lexicon-development books out of evaluation; retain inclusion probabilities and label the target population. Review concept-level accuracy separately from passage-level relevance. Mask method membership during annotation. Include double coding and adjudication. Estimate weighted precision and incremental relevant yield; recall requires adequate sampling of non-retrieved passages and uncertainty assessment. Do not equate candidate pool size with recall.
4. Existing v0.5 probability sample has 250 passages, 125 per language, from an evaluation frame of 298,787 passages (not the full 357,925). It can support its original design but cannot automatically be treated as a strict/broad stratified sample. Reuse labels only under recorded ID/content-hash rules; no unverified relevance labels are introduced here.
5. Freeze validated result tables before rewriting the single Atlas HTML. Preserve the current two HTML files until then.

## Reproduction

Run `python -m src.analysis.strict_broad_proxy` from repository root. It verifies source CSV blob hashes and broad totals, checks assignment uniqueness, writes three aggregate CSVs in reports/tables/strict_broad_audit, and requires only the Python standard library. The source CSVs and metadata are in data/processed; denominators are from reports/tables/02_corpus_overview.csv.

See also src/retrieval/evidence.py (strong_high_hits, candidate_status, matched_spans), src/retrieval/keyword_baselines.py, docs/lexical_retrieval_v05_report.md, docs/psyper_vs_retrieval_concepts_v05.md, and data/interim/retrieval/eval_passage_membership_v05.meta.json.
