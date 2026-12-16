from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common
from compute_metric import calculate


def truth():
    return [{"function_id": identity, "cwe_ids": cwe, "vulnerability_label": "1"} for identity, cwe in [("a", "CWE-119"), ("b", "CWE-119"), ("c", "CWE-399"), ("d", "CWE-399")]]


def outputs(zero=("a",), failures=()):
    return [{"function_id": identity, "minlevel": "1", "status": "execution_error" if identity in failures else "valid_zero" if identity in zero else "valid_warning", "warning_count": "" if identity in failures else "0" if identity in zero else "1", "exit_code": "1" if identity in failures else "0", "run_id": "test", "tool_version": "2.0.20"} for identity in "abcd"]


class MetricTests(unittest.TestCase):
    def test_expected_prevalence_difference(self):
        rows = {row["cwe_id"]: row for row in calculate(truth(), outputs())}
        self.assertEqual(rows["CWE-119"]["delta_pp"], 50)
        self.assertEqual(rows["CWE-399"]["delta_pp"], -50)
        self.assertEqual(rows["CWE-119"]["zero_rate_g"], .5)

    def test_error_is_excluded_from_zero_and_valid_baseline(self):
        row = calculate(truth(), outputs(failures=("d",)))[0]
        self.assertEqual((row["N"], row["N_valid"], row["M"], row["execution_failures"]), (4, 3, 1, 1))
        self.assertEqual(row["delta_pp"], 50)
        self.assertAlmostEqual(row["delta_valid_pp"], 100 / 3)

    def test_no_zero_warning_subset_is_undefined(self):
        self.assertEqual(calculate(truth(), outputs(zero=()))[0]["delta_pp"], "")

    def test_all_zero_warning_functions_give_zero_difference(self):
        self.assertTrue(all(row["delta_pp"] == 0 for row in calculate(truth(), outputs(zero=tuple("abcd")))))

    def test_multilabel_function_contributes_to_each_category(self):
        labels = truth()
        labels[0]["cwe_ids"] = "CWE-119;CWE-399"
        rows = calculate(labels, outputs())
        self.assertEqual(sum(row["n_g"] for row in rows), 5)

    def test_duplicate_or_missing_ids_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate(truth(), outputs() + outputs()[:1])
        with self.assertRaises(ValueError):
            calculate(truth(), outputs()[:-1])

    def test_conflicting_zero_status_is_rejected(self):
        rows = outputs()
        rows[0]["warning_count"] = "1"
        with self.assertRaises(ValueError):
            calculate(truth(), rows)

    def test_unknown_cwe_is_rejected(self):
        with self.assertRaises(ValueError):
            common.cwes("NVD-CWE-noinfo")


class ArtifactTests(unittest.TestCase):
    def test_empty_template_is_rejected(self):
        with tempfile.TemporaryDirectory(prefix="metric-unit-") as directory:
            path = Path(directory) / "empty.csv"
            path.write_text("function_id,cwe_ids\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                common.read_rows(path, ["function_id", "cwe_ids"])

    def test_real_output_is_preserved(self):
        with tempfile.TemporaryDirectory(prefix="metric-unit-") as directory:
            path = Path(directory) / "output.csv"
            common.write_csv(path, ["x"], [{"x": 1}])
            with self.assertRaises(ValueError):
                common.write_csv(path, ["x"], [{"x": 2}])
            self.assertIn("1", path.read_text())

    def test_writes_into_raw_are_rejected(self):
        with tempfile.TemporaryDirectory(prefix="metric-unit-") as directory:
            with patch.object(common, "ROOT", Path(directory)):
                with self.assertRaises(ValueError):
                    common.write_csv(Path(directory) / "data/raw/source.csv", ["x"], [])

    def test_warning_parser_checks_csv_schema(self):
        with self.assertRaises(ValueError):
            common.warning_count("diagnostic only\n", 1)
        self.assertEqual(common.warning_count("File,Line,Level\n", 1), 0)
        self.assertEqual(common.warning_count('File,Line,Level\n"a.c",2,4\n', 1), 1)


if __name__ == "__main__":
    unittest.main()
