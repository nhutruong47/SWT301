"""Shared CSV, manifest and static-analyzer helpers."""
from __future__ import annotations
import csv
import hashlib
import io
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_FIELDS = ["function_id", "source_path", "sha256", "cwe_ids", "cve_id", "commit_id", "language", "split"]
TRUTH_FIELDS = ["function_id", "cwe_ids", "vulnerability_label", "evidence_url", "audit_status", "reviewer", "notes"]
OUTPUT_FIELDS = ["function_id", "minlevel", "status", "warning_count", "exit_code", "runtime_seconds", "tool_version", "input_sha256", "run_id", "stdout_path", "stderr_path"]
SUMMARY_FIELDS = ["minlevel", "cwe_id", "N", "N_valid", "execution_failures", "M", "n_g", "n_valid_g", "m_g", "p_all", "p_zero", "delta_pp", "p_valid", "delta_valid_pp", "zero_rate_g"]
VALID_STATUSES = {"valid_zero", "valid_warning"}
ERROR_STATUSES = {"execution_error", "timeout", "invalid_output"}


def cwes(value: str) -> set[str]:
    parts = [p.strip() for p in value.split(";") if p.strip()]
    if not parts or any(not re.fullmatch(r"CWE-[1-9][0-9]*", p) for p in parts):
        raise ValueError("cwe_ids must contain specific CWE identifiers separated by semicolons")
    return set(parts)


def read_rows(path: Path, required: list[str]) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        missing = set(required) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path}: missing columns {sorted(missing)}")
        rows = []
        for row in reader:
            if None in row or any(row.get(k) is None for k in required):
                raise ValueError(f"{path}: malformed CSV row {reader.line_num}")
            rows.append({k: (v or "").strip() for k, v in row.items()})
    if not rows:
        raise ValueError(f"{path}: template has no data rows")
    return rows


def check_output_available(path: Path) -> None:
    if not path.exists() or path.stat().st_size == 0:
        return
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as handle:
            if not list(csv.DictReader(handle)):
                return
    elif path.read_text(encoding="utf-8").startswith("PENDING"):
        return
    raise ValueError(f"Refusing to overwrite existing results: {path}")


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    if path.resolve().is_relative_to((ROOT / "data/raw").resolve()):
        raise ValueError("Raw input files are immutable; choose a derived-output path")
    check_output_available(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temporary, path)
    finally:
        if temporary and temporary.exists():
            temporary.unlink()


def load_sample(path: Path, split: str) -> list[dict[str, str]]:
    rows = read_rows(path, SAMPLE_FIELDS)
    if split == "main" and len(rows) != 100:
        raise ValueError("The current main-study design requires exactly 100 frozen functions")
    ids, hashes, cve_ids = set(), set(), set()
    for row in rows:
        if not row["function_id"] or row["function_id"] in ids:
            raise ValueError("Sample function_id must be nonempty and unique")
        if row["split"] != split or row["language"] not in {"C", "C++"}:
            raise ValueError("Sample split or language does not match the design")
        if not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]):
            raise ValueError("Sample sha256 must have 64 lowercase hex characters")
        if not re.fullmatch(r"CVE-[0-9]{4}-[0-9]{4,}", row["cve_id"]) or not row["commit_id"]:
            raise ValueError("Sample requires a CVE and source commit")
        if row["sha256"] in hashes or row["cve_id"] in cve_ids:
            raise ValueError("Sample must have unique code hashes and at most one function per CVE")
        cwes(row["cwe_ids"])
        source = (ROOT / row["source_path"]).resolve()
        if not source.is_relative_to(ROOT) or source.suffix.lower() not in {".c", ".cpp"}:
            raise ValueError("source_path must be a .c/.cpp file inside the repository")
        if not source.is_file() or hashlib.sha256(source.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Missing source or SHA-256 mismatch: {row['function_id']}")
        ids.add(row["function_id"])
        hashes.add(row["sha256"])
        cve_ids.add(row["cve_id"])
    for peer in [ROOT / "data/pilot_sample.csv", ROOT / "data/full_sample.csv"]:
        if peer.resolve() == path.resolve() or not peer.exists():
            continue
        with peer.open(encoding="utf-8-sig", newline="") as handle:
            other_hashes = {r.get("sha256") for r in csv.DictReader(handle)}
        if hashes & other_hashes:
            raise ValueError("Pilot/main sample code hashes overlap")
    return rows


def analyzer_version(executable: str) -> str:
    result = subprocess.run([executable, "--version"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
    match = re.search(r"\b[0-9]+\.[0-9]+\.[0-9]+\b", result.stdout)
    if result.returncode != 0 or not match:
        raise ValueError("Cannot determine Flawfinder version")
    return match.group(0)


def warning_count(stdout: str, minlevel: int) -> int:
    try:
        return _parse_warning_count(stdout, minlevel)
    except csv.Error as error:
        raise ValueError(f"Unreadable analyzer CSV: {error}") from error


def _parse_warning_count(stdout: str, minlevel: int) -> int:
    reader = csv.DictReader(io.StringIO(stdout.lstrip("\ufeff")), strict=True)
    if not {"File", "Line", "Level"}.issubset(set(reader.fieldnames or [])):
        raise ValueError("Flawfinder output is missing the expected CSV header")
    count = 0
    for row in reader:
        if None in row or not row.get("File"):
            raise ValueError("Malformed analyzer output")
        if int(row["Line"]) < 1 or not 0 <= int(row["Level"]) <= 5:
            raise ValueError("Invalid warning location or risk level")
        if int(row["Level"]) >= minlevel:
            count += 1
    return count
