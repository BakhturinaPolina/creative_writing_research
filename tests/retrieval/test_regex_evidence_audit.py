"""Unit checks for the retained-evidence audit (standard library)."""
import unittest
from src.analysis.regex_evidence_audit import overlap, intervals, specific, lexical, Stats


def hit(start, end, term="regex:grammatical_person", tier="regex:concept_specific"):
    return {"start": start, "end": end, "term": term, "tier": tier}


class TestRegexAudit(unittest.TestCase):
    def test_overlap_half_open(self):
        self.assertFalse(overlap([hit(0, 5)], [hit(5, 10)]))
        self.assertTrue(overlap([hit(0, 5)], [hit(4, 10)]))
        self.assertFalse(overlap([], [hit(4, 10)]))

    def test_intervals(self):
        self.assertEqual(intervals([hit(5, 9), hit(-1, 0), hit(0, 3)]),
                         [hit(0, 3), hit(5, 9)])

    def test_evidence_classes(self):
        self.assertTrue(specific(hit(0, 4)))
        self.assertFalse(specific(hit(0, 4, "regex:general_pov")))
        self.assertFalse(lexical(hit(0, 4, "point of view", "academic_high")))
        self.assertTrue(lexical(hit(0, 4, "focalization", "academic_high")))

    def test_partition(self):
        s = Stats()
        s.add("p", "b", True, False, False, True)
        s.add("p", "b", False, True, False, False)
        s.add("q", "b", True, True, True, False)
        s.add("r", "c", False, False, False, False)
        self.assertEqual(s.values(), [4, 3, 2, 2, 2, 1, 1, 1, 1, 1])


if __name__ == "__main__":
    unittest.main()
