"""Export figures from measured summary rows, refusing empty result templates."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from common import ROOT, SUMMARY_FIELDS, read_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", type=Path, default=ROOT / "results/summary.csv")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "figures")
    args = parser.parse_args()
    rows = [r for r in read_rows(args.summary, SUMMARY_FIELDS) if r["minlevel"] == "1" and r["p_zero"] and r["delta_pp"]]
    if not rows:
        raise ValueError("No estimable minlevel=1 summary rows")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    args.output_dir.mkdir(parents=True, exist_ok=True)
    labels = [r["cwe_id"] for r in rows]
    width = max(8, len(rows) * 0.7)
    destination = [args.output_dir / "fig1_distribution.png", args.output_dir / "fig2_comparison.png"]
    metadata_path = args.output_dir / "plot_metadata.json"
    if any(p.exists() for p in [*destination, metadata_path]):
        raise ValueError("Existing figures are preserved; choose a new output directory")
    positions = list(range(len(rows)))
    figure, axis = plt.subplots(figsize=(width, 5))
    axis.bar([p - .2 for p in positions], [100 * float(r["p_all"]) for r in rows], width=.4, label=f"Full sample N={rows[0]['N']}")
    axis.bar([p + .2 for p in positions], [100 * float(r["p_zero"]) for r in rows], width=.4, label=f"Valid zero-warning subset M={rows[0]['M']}")
    axis.set_xticks(positions, labels, rotation=45, ha="right")
    axis.set_ylabel("Prevalence (%)")
    axis.legend()
    figure.tight_layout()
    figure.savefig(destination[0], dpi=300)
    plt.close(figure)
    figure, axis = plt.subplots(figsize=(width, 5))
    axis.bar(labels, [float(r["delta_pp"]) for r in rows])
    axis.axhline(0, color="black", linewidth=.8)
    axis.set_ylabel("Prevalence difference (percentage points)")
    axis.tick_params(axis="x", rotation=45)
    figure.tight_layout()
    figure.savefig(destination[1], dpi=300)
    plt.close(figure)
    metadata = {"summary_sha256": hashlib.sha256(args.summary.read_bytes()).hexdigest(), "matplotlib_version": matplotlib.__version__, "minlevel": 1, "N": int(rows[0]["N"]), "M": int(rows[0]["M"]), "dpi": 300, "figures": [p.name for p in destination]}
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print("Saved two measured-result figures at 300 DPI.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ImportError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
