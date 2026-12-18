"""Retained regex evidence and cross-concept span overlap audit.

Run: python -m src.analysis.regex_evidence_audit
This does not rerun retrieval or establish semantic relevance.
"""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from src.analysis.strict_broad_proxy import ROOT, EXPECTED, STRONG, WEAK, surface, git_blob_sha, write_csv

HEAD = ["assignments", "unique_passages", "books", "has_specific_regex",
        "has_strong_lexical", "both", "regex_without_strong_lexical", "neither",
        "single_specific_pattern_without_strong_lexical", "regex_overlaps_strong_lexical"]
INACTIVE = {"context_only", "demoted", "ambiguous_demoted",
            "regex:context_only", "regex:ambiguous_unrelated"}


def specific(h):
    return h["tier"] == "regex:concept_specific" and h["term"] != "regex:general_pov"


def lexical(h):
    return h["tier"] in STRONG and surface(h["term"]) not in WEAK


def intervals(hits):
    return sorted((h for h in hits if isinstance(h["start"], int)
                   and isinstance(h["end"], int) and 0 <= h["start"] < h["end"]),
                  key=lambda h: (h["start"], h["end"]))


def overlap(a, b):
    i = j = 0
    while i < len(a) and j < len(b):
        x, y = a[i], b[j]
        if x["start"] < y["end"] and y["start"] < x["end"]:
            return True
        if x["end"] <= y["start"]:
            i += 1
        else:
            j += 1
    return False


class Stats:
    def __init__(self):
        self.n = self.r = self.l = self.both = self.neither = self.single = self.overlap = 0
        self.p, self.b = set(), set()

    def add(self, p, b, r, l, o, single):
        self.n += 1
        self.p.add(p)
        self.b.add(b)
        self.r += bool(r)
        self.l += bool(l)
        self.both += bool(r and l)
        self.neither += not r and not l
        self.single += bool(single)
        self.overlap += bool(o)

    def values(self):
        return [self.n, len(self.p), len(self.b), self.r, self.l, self.both,
                self.r - self.both, self.neither, self.single, self.overlap]


def run(root, out):
    csv.field_size_limit(2**30)
    summary, concepts, patterns, pairs = [], [], [], []
    for lang in ("en", "de"):
        sha, n, npass, nbooks = EXPECTED[lang]
        path = root / f"data/processed/pov_baseline_b_v03_lexical_{lang}.csv"
        if git_blob_sha(path) != sha:
            raise ValueError(f"{lang}: source differs from audited blob")
        total = Stats()
        by_c, by_r, by_p = defaultdict(Stats), defaultdict(Stats), defaultdict(list)
        seen, core, strong_passages, strong_books = set(), set(), set(), set()
        with path.open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                p, b, c = (row[k] for k in ("passage_id", "book_id", "retrieval_concept_id"))
                if row["language"] != lang or row["candidate_status"] != "literal_qualified":
                    raise ValueError("Unexpected row")
                if (p, c) in seen:
                    raise ValueError(f"Duplicate assignment {p}, {c}")
                seen.add((p, c))
                h = json.loads(row["matched_spans"])
                rs = intervals(x for x in h if specific(x))
                ls = intervals(x for x in h if lexical(x))
                ac = intervals(x for x in h if x["tier"] not in INACTIVE)
                names = {x["term"] for x in rs}
                r, l = bool(rs), bool(ls)
                single = r and not l and len(names) == 1
                o = overlap(rs, ls)
                total.add(p, b, r, l, o, single)
                by_c[c].add(p, b, r, l, o, single)
                if r or l:
                    core.add(p)
                if l:
                    strong_passages.add(p)
                    strong_books.add(b)
                for name in names:
                    by_r[c, name].add(p, b, True, l,
                                      overlap([x for x in rs if x["term"] == name], ls), single)
                by_p[p].append((c, b, rs, ac))
        if (len(seen), len(total.p), len(total.b)) != (n, npass, nbooks):
            raise ValueError("Broad reconstruction failed")
        if total.r + total.l - total.both + total.neither != n:
            raise ValueError("Evidence partition failed")
        summary.append([lang, *total.values(), len(core), len(strong_passages),
                        len(core - strong_passages), len(strong_books)])
        concepts.extend([lang, c, *s.values()] for c, s in sorted(by_c.items()))
        patterns.extend([lang, c, name, *s.values()] for (c, name), s in sorted(by_r.items()))
        by_pair = defaultdict(lambda: [0, 0, 0, 0, 0, set()])
        for arr in by_p.values():
            arr.sort(key=lambda x: x[0])
            for i, (ca, ba, ra, aa) in enumerate(arr):
                for cb, bb, rb, ab in arr[i+1:]:
                    if ba != bb:
                        raise ValueError("Inconsistent book IDs within passage")
                    s = by_pair[ca, cb]
                    rr, a, b = overlap(ra, rb), overlap(ra, ab), overlap(rb, aa)
                    s[0] += 1
                    s[1] += rr
                    s[2] += a
                    s[3] += b
                    s[4] += a or b
                    if a or b:
                        s[5].add(ba)
        pairs.extend([lang, a, b, *s[:5], len(s[5])]
                     for (a, b), s in sorted(by_pair.items()))
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "regex_evidence_summary.csv", ["language", *HEAD,
              "core_proxy_passages", "strong_lexical_proxy_passages",
              "core_minus_strong_lexical_passages", "strong_lexical_proxy_books"], summary)
    write_csv(out / "regex_evidence_concepts.csv", ["language", "retrieval_concept_id", *HEAD], concepts)
    write_csv(out / "regex_evidence_patterns.csv", ["language", "retrieval_concept_id", "pattern", *HEAD], patterns)
    write_csv(out / "regex_cross_concept_overlap.csv", ["language", "concept_a", "concept_b",
              "coassigned_passages", "specific_regex_regex_overlap", "a_regex_overlaps_b_active",
              "b_regex_overlaps_a_active", "either_regex_overlap", "books_with_either_regex_overlap"], pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    run(args.root, args.out or args.root / "reports/tables/strict_broad_audit")
