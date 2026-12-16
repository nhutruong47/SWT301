from contextlib import redirect_stdout
import csv
import hashlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common
import run_experiment
from compute_metric import calculate


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="synthetic-pipeline-test-")
        self.root = Path(self.directory.name).resolve()
        self.sample = self.root / "data/pilot_sample.csv"
        self.sample.parent.mkdir()
        rows = []
        for index, code in enumerate(["int answer(void) { return 42; }\n", "void copy(char *d, const char *s) { strcpy(d, s); }\n"]):
            path = self.root / f"synthetic-{index}.c"
            path.write_text(code, encoding="utf-8")
            rows.append({"function_id": f"SYNTHETIC-{index}", "source_path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "cwe_ids": "CWE-399" if index == 0 else "CWE-119", "cve_id": f"CVE-9999-000{index}", "commit_id": "synthetic-test-only", "language": "C", "split": "pilot"})
        with self.sample.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=common.SAMPLE_FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        self.output = self.root / "results/pilot.csv"
        self.log = self.root / "results/pilot.txt"
        self.argv = ["run_experiment.py", "--sample", str(self.sample), "--split", "pilot", "--output", str(self.output), "--log", str(self.log)]
        self.patches = [patch.object(common, "ROOT", self.root), patch.object(run_experiment, "ROOT", self.root), patch.object(sys, "argv", self.argv)]
        for context in self.patches:
            context.start()

    def tearDown(self):
        for context in reversed(self.patches):
            context.stop()
        self.directory.cleanup()

    def run_silently(self):
        with redirect_stdout(io.StringIO()):
            run_experiment.main()
        return common.read_rows(self.output, common.OUTPUT_FIELDS)

    @unittest.skipUnless(shutil.which("flawfinder"), "Flawfinder CLI not installed")
    def test_real_static_analyzer_and_metric_on_synthetic_inputs(self):
        rows = self.run_silently()
        self.assertEqual([r["status"] for r in rows], ["valid_zero", "valid_warning"])
        labels = [{"function_id": "SYNTHETIC-0", "cwe_ids": "CWE-399", "vulnerability_label": "1"}, {"function_id": "SYNTHETIC-1", "cwe_ids": "CWE-119", "vulnerability_label": "1"}]
        summary = {r["cwe_id"]: r for r in calculate(labels, rows)}
        self.assertEqual(summary["CWE-399"]["delta_pp"], 50)
        self.assertEqual(summary["CWE-119"]["delta_pp"], -50)
        for row in rows:
            self.assertTrue((self.root / row["stdout_path"]).exists())
            self.assertTrue((self.root / row["stderr_path"]).exists())

    def test_changed_input_hash_stops_before_result_creation(self):
        (self.root / "synthetic-0.c").write_text("int changed(void) { return 0; }\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.run_silently()
        self.assertFalse(self.output.exists())
        self.assertFalse(self.log.exists())

    def test_timeout_is_not_a_zero_warning_run(self):
        with patch.object(run_experiment, "analyzer_version", return_value="2.0.20"):
            with patch.object(run_experiment.subprocess, "run", side_effect=subprocess.TimeoutExpired(["synthetic"], 1)):
                rows = self.run_silently()
        self.assertTrue(all(r["status"] == "timeout" and r["warning_count"] == "" for r in rows))

    def test_invalid_csv_is_not_a_zero_warning_run(self):
        invalid = subprocess.CompletedProcess(["synthetic"], 0, stdout="not the expected csv\n", stderr="")
        with patch.object(run_experiment, "analyzer_version", return_value="2.0.20"):
            with patch.object(run_experiment.subprocess, "run", return_value=invalid):
                rows = self.run_silently()
        self.assertTrue(all(r["status"] == "invalid_output" and r["warning_count"] == "" for r in rows))


if __name__ == "__main__":
    unittest.main()
