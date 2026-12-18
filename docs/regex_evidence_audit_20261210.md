# Concept-specific regex audit — 2026-12-10

Follow-up to strict_broad_retrieval_audit_20261210.md. Same frozen lexical v0.3 exports and corpus snapshot (2026-11-22); no change to dictionaries, matcher, corpus or HTML.

## Design

All 12,023 accepted passage–concept assignments were read in full from the pinned EN and DE CSV blobs; uniqueness and the original passage/book totals were checked. Classify **retained evidence** by whether a valid half-open span is a non-general concept-specific regex (R), or a non-weak strong-tier lexical span (L, regardless of origin). The four categories R only, L only, both, neither are mutually exclusive. Regex-only here means no retained strong lexical span, **not** absence of other lexical/contextual evidence and **not** a counterfactual retrieval result. A match can support multiple concepts; counts are not independent across assignments.

Pattern rows report distinct assignments containing each observed regex name for a given concept; counts cannot generally be summed across patterns. No unobserved pattern/concept combinations are generated. All observed regex-without-strong-lexical assignments in this snapshot have exactly one distinct specific pattern. We also identify overlap between regex and strong lexical spans within an assignment, and overlap across different concepts in the same paragraph. For cross-concept overlap, "active" means a retained span excluding explicit context/demoted/ambiguous tiers (not necessarily qualifying alone). Intervals overlap when they share at least one character; touching endpoints do not overlap. Overlap is diagnostic, not proof of semantic equivalence, double counting or error.

Cross-concept table contains observed pairs only (589 rows total); no zero-pair rows. It includes extreme paragraphs and uses the frozen raw broad assignments; do not compare counts directly with the no-extreme adjusted network in Concept Relationships. Both directional overlap counts may be positive; use either_regex_overlap for the union. Neither statistical significance nor new pair lift is estimated here.

## Results

| Language | Broad assignments | L only | L and R | R without L | Neither |
|---|---:|---:|---:|---:|---:|
| EN | 10643 | 2422 | 1796 | 4370 | 2055 |
| DE | 1380 | 525 | 380 | 393 | 82 |

Core proxy has 6008 EN / 904 DE passages; requiring a retained strong lexical span gives 3378 / 681 passages and 309 / 62 books. Differences: 2630 / 223 passages (43.8% / 24.7% of core). This does not predict an independent no-regex run because deduplication may suppress alternate evidence and the exported spans are not the full pre-gate candidate inventory.

EN: grammatical_person accounts for 1641 first-person, 1523 third-person and 442 second-person R-without-L assignments; focalization_zero accounts for the remaining 764. DE: omniscient_de 125, auktorial 96, personal_erzaehl 50, grammatical_third_person 48, grammatical_first_person 38, thought_representation 27, switching_consistency 9. These are counts of retained evidence, not false positives.

Illustrative raw pair counts: EN internal focalization × third person has 57 of 71 coassigned passages with cross-concept regex overlap; EN zero focalization × third person 96/470; DE perspective_general × stance_figural 19/37; DE focalization_variable × switching_consistency 12/12; DE first × third person 12/39. These are not estimates of inflated associations: the same phrase may legitimately express more than one concept. Investigate disjoint evidence as a sensitivity analysis, with the original eligible universe and length/book stratification.

## Rule review priorities (proposals, not changes)

Source: config/pov_lexicon_psyper_en_de_v0.3.yml, config/regex_concept_map_v03.yml, src/retrieval/evidence.py and regex_map.py.

1. DE omniscient_de matches allwissen* as well as nullfokalisier*. EN focalization_zero matches omniscient/omniscience. Separate explicit zero-focalization terminology from omniscience/craft descriptions in annotation; do not equate the latter automatically with Genette's category.
2. DE auktorial matches auktorial*; personal_erzaehl matches personal* followed by erzähl*/perspektiv*. Keep stance and focalization distinct, test explicit narrative context and inspect ambiguous examples. Current mappings do not assign auktorial directly to zero focalization.
3. EN grammatical_person matches first/second/third person alone; DE grammatical_third_person includes dritte Person and Er-/Sie-Perspektive/Form; distinguish literary discourse from grammar instruction or other uses. DE grammatical_person_generic is supporting_insufficient but maps to all three person concepts without concept filters. Review whether separate person-specific filters should constrain the supporting route. This is a code-inspection risk, not a measured error rate.
4. DE switching_consistency matches Perspektivwechsel/sprung/bruch/fehler variants. Distinguish technique description from evaluation of errors and from variable focalization; inspect the 12/12 raw overlap example.
5. For each high-risk pattern sample R-without-L, R+L and L-only assignments where available. Blind annotators to the retrieval route. Record passage relevance, exact concept match, context (literary vs nonliterary), and whether the same span legitimately supports multiple concepts. Sample by language and book, exclude lexicon-development books for independent evaluation. Diagnostic convenience samples must not be used as population precision estimates.

## Reproduction and files

Run `python -m src.analysis.regex_evidence_audit` from repository root; the script imports pinned hashes and lexical definitions from strict_broad_proxy.py. Outputs:
- regex_evidence_summary.csv (2 rows)
- regex_evidence_concepts.csv (observed concepts, 68 rows)
- regex_evidence_patterns.csv (observed pattern/concept combinations, 15 rows)
- regex_cross_concept_overlap.csv (589 observed pair rows)

All CSVs were calculated from complete source exports via a connector-side parser; On 18 December 2026 all four unit tests passed and the Python audit reproduced all four CSVs byte for byte. No copyrighted passage text is exported. Keep these exploratory results separate from independently rerun strict/core/broad retrieval and from human-validated relevance.

Next: create an explicit expert-reviewed strict term inventory and run a matched-universe experiment with a separate regex factor (on/off) and gate policy. Do not silently change the dictionary or infer recall from candidate counts.
