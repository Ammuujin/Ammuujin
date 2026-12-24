import json
import unittest
from decimal import Decimal

from check import EXAMPLES, Score, operating_margin, score


class FilingCheckTests(unittest.TestCase):
    def setUp(self):
        self.cases = json.loads(EXAMPLES.read_text(encoding="utf-8"))
        self.valid = self.cases["correct"]

    def test_fixture_isolates_each_failure(self):
        expected = {
            "correct": Score(True, True, True),
            "wrong year": Score(True, True, False),
            "wrong unit": Score(True, False, True),
            "wrong value": Score(False, True, True),
        }
        actual = {name: score(case) for name, case in self.cases.items()}
        self.assertEqual(actual, expected)
        self.assertEqual([name for name, s in actual.items() if s.passed], ["correct"])

    def test_year_comes_from_the_question(self):
        answer = self.cases["wrong year"]
        self.assertFalse(score(answer, "2024").passed)
        self.assertTrue(score(answer, "2023").passed)

    def test_order_of_citations_does_not_matter(self):
        self.assertTrue(
            score({**self.valid, "cells": self.valid["cells"][::-1]}).passed
        )

    def test_exact_evidence_required(self):
        cells = self.valid["cells"]
        for bad in (
            None,
            cells[:1],
            cells * 2,
            cells + ["2023.revenue"],
            [cells[0], cells[0]],
            [cells[0], []],
            "2024.revenue",
        ):
            with self.subTest(cells=bad):
                self.assertEqual(
                    score({**self.valid, "cells": bad}), Score(True, True, False)
                )

    def test_invalid_number_does_not_hide_valid_evidence(self):
        for bad in (None, "NaN", "Infinity", "12.5%", True, "12.501"):
            with self.subTest(value=bad):
                self.assertEqual(
                    score({**self.valid, "value": bad}), Score(False, True, True)
                )

    def test_missing_fields(self):
        self.assertEqual(score({}), Score(False, False, False))

    def test_rounding_and_losses(self):
        self.assertEqual(operating_margin(32, 1), Decimal("3.13"))
        self.assertEqual(operating_margin(32, -1), Decimal("-3.13"))

    def test_zero_revenue(self):
        with self.assertRaises(ValueError):
            operating_margin(0, 10)


if __name__ == "__main__":
    unittest.main()
