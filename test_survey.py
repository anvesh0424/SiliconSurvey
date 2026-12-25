import unittest
from survey import load, rank, report


class SurveyTests(unittest.TestCase):
    rows = load("demo.json")

    def test_specific(self):
        self.assertEqual(rank(self.rows, "SRAM")[0][1], self.rows[0])

    def test_empty(self):
        self.assertIn("No matching", report(self.rows, "photonic"))

    def test_flags(self):
        output = report(self.rows, "inference")
        for flag in ("Different precision", "Missing node", "Different workload"):
            self.assertIn(flag, output)

    def test_location(self):
        self.assertIn("Figure 3", report(self.rows, "gating"))

    def test_limit(self):
        self.assertEqual(report(self.rows, "memory", 1).count("Synthetic"), 1)
