"""Export the saved, aggregate association estimates from the public atlas.

This is an export/integrity check, not a reconstruction of the original
adjusted co-occurrence or bootstrap analysis.
"""
import argparse
import csv
import io
import json
import math
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


class AtlasDataParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.active = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "script" and dict(attrs).get("id") == "data":
            self.active = True

    def handle_endtag(self, tag):
        if tag == "script":
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.parts.append(data)


def csv_text(rows):
    if not rows:
        raise ValueError("Empty aggregate table")
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
                         if isinstance(value, (dict, list)) else value
                         for key, value in row.items()})
    return out.getvalue()


def validate(data):
    concepts = {row["id"] for row in data["concepts"]}
    assert len(concepts) == 36
    pairs = data["pairs"]
    assert Counter(row["language"] for row in pairs) == {"en": 630, "de": 630}
    assert len({(row["language"], *sorted((row["a"], row["b"]))) for row in pairs}) == 1260
    assert Counter(row["language"] for row in pairs if row["q"] is not None) == {"en": 547, "de": 314}
    assert Counter(row["language"] for row in pairs if row["robust_positive"]) == {"en": 48, "de": 12}
    for row in pairs:
        assert row["a"] in concepts and row["b"] in concepts and row["a"] != row["b"]
        assert 0 <= row["observed"] <= min(row["support_a"], row["support_b"])
        if row["expected_adjusted"] and row["adjusted_lift"] is not None:
            assert math.isclose(row["observed"]/row["expected_adjusted"],
                                row["adjusted_lift"], rel_tol=1e-10, abs_tol=1e-10)
    diff = data["diff"]
    assert len(diff) == len({tuple(sorted((row["a"], row["b"]))) for row in diff}) == 630
    eligible = [r for r in diff if r["en_count"] >= 10 and r["de_count"] >= 10
                and r["en_books"] >= 5 and r["de_books"] >= 5
                and r["en_overlap"] is not None and r["de_overlap"] is not None
                and r["en_overlap"] <= .5 and r["de_overlap"] <= .5]
    intervals = [r for r in eligible if r["ci_low"] is not None and r["ci_high"] is not None]
    assert len(eligible) == 8 and len(intervals) == 6
    assert all(r["ci_low"] <= 0 <= r["ci_high"] for r in intervals)
    assert len(data["items"]) == 322
    assert all(r["size"] in (3, 4) and len(r["concepts"]) == r["size"]
               for r in data["items"])


def main():
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas", type=Path, default=root / "docs/index.html")
    parser.add_argument("--output", type=Path, default=root / "reports/tables/atlas_relationships")
    parser.add_argument("--check", action="store_true", help="Check existing CSVs without changing them")
    args = parser.parse_args()
    source = AtlasDataParser()
    source.feed(args.atlas.read_text(encoding="utf-8"))
    data = json.loads("".join(source.parts))
    validate(data)
    tables = {"pair_estimates.csv": data["pairs"], "bilingual_differences.csv": data["diff"],
              "higher_order_combinations.csv": data["items"]}
    for filename, rows in tables.items():
        path = args.output / filename
        expected = csv_text(rows)
        if args.check:
            if path.read_text(encoding="utf-8") != expected:
                raise ValueError(f"{filename} differs from the atlas")
        else:
            args.output.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8", newline="")
    print("Atlas aggregate checks passed: 1,260 pairs; 630 bilingual comparisons; 322 combinations.")


if __name__ == "__main__":
    main()
