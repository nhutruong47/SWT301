"""Environment smoke check for Flawfinder CLI; the course filename is retained."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from common import analyzer_version, warning_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--flawfinder", default=shutil.which("flawfinder") or "flawfinder")
    args = parser.parse_args()
    version = analyzer_version(args.flawfinder)
    if version != "2.0.20":
        raise ValueError(f"Expected Flawfinder 2.0.20, found {version}")
    with tempfile.TemporaryDirectory(prefix="flawfinder-smoke-") as directory:
        source = Path(directory) / "smoke.c"
        source.write_text("int answer(void) { return 42; }\n", encoding="utf-8")
        result = subprocess.run([args.flawfinder, "--csv", "--minlevel=1", str(source)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
        if result.returncode != 0:
            raise ValueError("Synthetic environment smoke run failed")
        count = warning_count(result.stdout, 1)
    print(json.dumps({"mode": "synthetic_environment_smoke", "tool": "Flawfinder", "version": version, "warnings": count, "api_used": False, "research_results_written": False}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
