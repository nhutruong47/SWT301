"""Run a frozen function manifest through Flawfinder without executing C/C++."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from common import ROOT, OUTPUT_FIELDS, analyzer_version, check_output_available, load_sample, warning_count, write_csv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", type=Path, required=True)
    parser.add_argument("--split", choices=["pilot", "main"], required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--minlevels", type=int, nargs="+", default=[1])
    parser.add_argument("--timeout", type=float, default=30)
    parser.add_argument("--flawfinder", default=shutil.which("flawfinder") or "flawfinder")
    args = parser.parse_args()
    if args.timeout <= 0 or len(set(args.minlevels)) != len(args.minlevels) or any(x not in range(6) for x in args.minlevels):
        raise ValueError("Timeout must be positive and minlevels must be unique values from 0 to 5")
    rows = load_sample(args.sample, args.split)
    for output in [args.output, args.log]:
        resolved = output.resolve()
        if not resolved.is_relative_to(ROOT) or resolved.is_relative_to(ROOT / "data"):
            raise ValueError("Output/log paths must be inside the repo and outside data/")
        check_output_available(output)
    if args.output.resolve() == args.log.resolve():
        raise ValueError("Output and log paths must differ")
    version = analyzer_version(args.flawfinder)
    if version != "2.0.20":
        raise ValueError(f"Expected Flawfinder 2.0.20, found {version}")
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run_dir = ROOT / "results/runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    metadata = {"run_id": run_id, "split": args.split, "sample_sha256": hashlib.sha256(args.sample.read_bytes()).hexdigest(), "tool_version": version, "minlevels": args.minlevels, "timeout_seconds": args.timeout, "python": sys.version, "sample_size": len(rows)}
    (run_dir / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    args.log.parent.mkdir(parents=True, exist_ok=True)
    outputs = []
    with args.log.open("w", encoding="utf-8") as log:
        log.write(json.dumps({"event": "run_started", **metadata}) + "\n")
        for index, row in enumerate(rows):
            for level in args.minlevels:
                source = (ROOT / row["source_path"]).resolve()
                stem = f"{index:04d}-level{level}"
                stdout_path, stderr_path = run_dir / f"{stem}.stdout.csv", run_dir / f"{stem}.stderr.txt"
                command = [args.flawfinder, "--csv", f"--minlevel={level}", str(source)]
                start = time.perf_counter()
                stdout, stderr, exit_code, count, status = "", "", "", "", "execution_error"
                try:
                    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=args.timeout)
                    stdout, stderr, exit_code = result.stdout, result.stderr, result.returncode
                    if exit_code == 0:
                        try:
                            count = warning_count(stdout, level)
                            status = "valid_warning" if count else "valid_zero"
                        except (ValueError, TypeError, KeyError) as error:
                            status = "invalid_output"
                            stderr += f"\nCSV validation failed: {error}"
                except subprocess.TimeoutExpired as error:
                    status = "timeout"
                    stdout = error.stdout or b""
                    stderr = error.stderr or b""
                    stdout = stdout.decode("utf-8", errors="replace") if isinstance(stdout, bytes) else stdout
                    stderr = stderr.decode("utf-8", errors="replace") if isinstance(stderr, bytes) else stderr
                except OSError as error:
                    stderr = str(error)
                stdout_path.write_text(stdout, encoding="utf-8")
                stderr_path.write_text(stderr, encoding="utf-8")
                output = {"function_id": row["function_id"], "minlevel": level, "status": status, "warning_count": count, "exit_code": exit_code, "runtime_seconds": round(time.perf_counter() - start, 6), "tool_version": version, "input_sha256": row["sha256"], "run_id": run_id, "stdout_path": stdout_path.relative_to(ROOT).as_posix(), "stderr_path": stderr_path.relative_to(ROOT).as_posix()}
                outputs.append(output)
                log.write(json.dumps({"event": "function_completed", "command": command, **output}, ensure_ascii=False) + "\n")
                log.flush()
        write_csv(args.output, OUTPUT_FIELDS, outputs)
        log.write(json.dumps({"event": "run_finished", "rows": len(outputs), "output": str(args.output)}) + "\n")
    print(json.dumps({"run_id": run_id, "rows": len(outputs), "failures": sum(r["status"] not in {"valid_zero", "valid_warning"} for r in outputs), "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
