"""Audit retained lexical evidence, not independent retrieval performance.

Run from repository root: python -m src.analysis.strict_broad_proxy
Standard library only. Writes aggregate CSVs; never writes book text.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEAK = {"point of view", "pov", "povs", "viewpoint", "viewpoints"}
ACADEMIC = {"academic_high", "strong_academic"}
STRONG = ACADEMIC | {"strong_craft", "strong_paraphrase"}
MODES = ("strict_proxy", "core_proxy", "broad_frozen")
EXPECTED = {
    "en": ("4f0ece7851c9f94411674003eefa94442f60f7bc", 10643, 7380, 407),
    "de": ("ae90b827d98d451d877b8c8792bbe6f38ec93ffc", 1380, 941, 67),
}


def surface(term):
    return term.casefold().split(":")[-1].strip()


def flags(spans):
    high = [h for h in spans if h["tier"] in STRONG and surface(h["term"]) not in WEAK]
    strict = any(h["vocab_origin"] == "academic" and h["tier"] in ACADEMIC for h in high)
    regex = any(h["tier"] == "regex:concept_specific" and h["term"] != "regex:general_pov" for h in spans)
    return strict, bool(high) or regex, True


def git_blob_sha(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def run(root, out):
    csv.field_size_limit(2**30)
    with (root / "reports/tables/02_corpus_overview.csv").open(encoding="utf-8", newline="") as f:
        denominators = {r["language"]: r for r in csv.DictReader(f)}
    summary, rule_rows = [], []
    counts = {}
    all_concepts = set()
    for lang in ("en", "de"):
        sha, n, npass, nbooks = EXPECTED[lang]
        path = root / f"data/processed/pov_baseline_b_v03_lexical_{lang}.csv"
        if git_blob_sha(path) != sha:
            raise ValueError(f"{lang}: input differs from audited Git blob")
        meta = json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8"))
        d = denominators[lang]
        if (meta["n_candidate_rows"], meta["n_unique_passages"], meta["n_paragraphs"], meta["processed_books"]) != (n, npass, int(d["eligible_paragraphs"]), int(d["analysis_set_books"])):
            raise ValueError(f"{lang}: metadata/denominator mismatch")
        if meta["lexicon_version"] != "0.3-draft":
            raise ValueError("Unexpected lexical version")
        seen, rules = set(), Counter()
        psets, bsets = [set() for _ in MODES], [set() for _ in MODES]
        totals = [0] * len(MODES)
        by = defaultdict(lambda: [0] * len(MODES))
        with path.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                p, b, c = r["passage_id"], r["book_id"], r["retrieval_concept_id"]
                if r["language"] != lang or r["candidate_status"] != "literal_qualified":
                    raise ValueError(f"Unexpected row: {p}, {c}")
                if (p, c) in seen:
                    raise ValueError(f"Duplicate assignment: {p}, {c}")
                seen.add((p, c))
                all_concepts.add(c)
                rules[r["selection_rule"]] += 1
                for i, keep in enumerate(flags(json.loads(r["matched_spans"]))):
                    if keep:
                        totals[i] += 1
                        by[c][i] += 1
                        psets[i].add(p)
                        bsets[i].add(b)
        if (totals[2], len(psets[2]), len(bsets[2])) != (n, npass, nbooks):
            raise ValueError(f"{lang}: broad reconstruction failed")
        if not (psets[0] <= psets[1] <= psets[2] and bsets[0] <= bsets[1] <= bsets[2]):
            raise ValueError("Non-nested sets")
        counts[lang] = by
        for i, mode in enumerate(MODES):
            summary.append([lang, mode, totals[i], len(psets[i]), len(bsets[i]), int(float(d["eligible_words"])), int(d["eligible_paragraphs"]), int(d["analysis_set_books"])])
        rule_rows.extend([lang, rule, value] for rule, value in sorted(rules.items()))
    if len(all_concepts) != 36:
        raise ValueError("Unexpected concept inventory")
    concept_rows = [[lang, c, *counts[lang].get(c, [0, 0, 0])] for lang in ("en", "de") for c in sorted(all_concepts)]
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "strict_broad_proxy_summary.csv", ["language", "mode", "assignments", "unique_passages", "books_with_hits", "eligible_words", "eligible_paragraphs", "analysis_books"], summary)
    write_csv(out / "strict_broad_proxy_concepts.csv", ["language", "retrieval_concept_id", "strict_proxy_assignments", "core_proxy_assignments", "broad_frozen_assignments"], concept_rows)
    write_csv(out / "strict_broad_proxy_rules.csv", ["language", "selection_rule", "assignments"], rule_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    run(args.root, args.out or args.root / "reports/tables/strict_broad_audit")
