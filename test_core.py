import tempfile
import unittest
from pathlib import Path

from my_reef.core import Reading, load_csv, summarize


class ReefTests(unittest.TestCase):
    def test_load_and_summarize(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "water.csv"
            path.write_text(
                "parameter,value\n temperature_c ,24\ntemperature_c,28\nph,8.2\n",
                encoding="utf-8",
            )
            report = summarize(load_csv(path))
        self.assertEqual(report["temperature_c"], {
            "count": 2, "mean": 26.0, "min": 24.0,
            "max": 28.0, "outside_range": 1,
        })
        self.assertAlmostEqual(report["ph"]["mean"], 8.2)

    def test_reference_boundaries_are_inclusive(self):
        report = summarize([Reading("ph", 8.0), Reading("ph", 8.4)])
        self.assertEqual(report["ph"]["outside_range"], 0)

    def test_empty_input(self):
        self.assertEqual(summarize([]), {})

    def test_invalid_rows_include_line_number(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            for row in ("ph,nan", "ph,inf", "ph,nope", "unknown,2", "ph,"):
                with self.subTest(row=row):
                    path.write_text("parameter,value\n" + row + "\n", encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "Line 2:"):
                        load_csv(path)

    def test_missing_column(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.csv"
            path.write_text("parameter\nph\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "requires"):
                load_csv(path)


if __name__ == "__main__":
    unittest.main()
