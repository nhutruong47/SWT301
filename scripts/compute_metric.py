"""Descriptive CWE prevalence and explicit valid-run sensitivity denominators."""
import argparse
from collections import defaultdict
from pathlib import Path
import sys
from common import ERROR_STATUSES, OUTPUT_FIELDS, SUMMARY_FIELDS, TRUTH_FIELDS, VALID_STATUSES, cwes, read_rows, write_csv


def calculate(truth, outputs):
    labels = {}
    for row in truth:
        identity = row["function_id"]
        if not identity or identity in labels or row["vulnerability_label"] != "1":
            raise ValueError("Ground truth needs unique IDs and vulnerability_label=1")
        labels[identity] = cwes(row["cwe_ids"])
    if not labels:
        raise ValueError("Ground truth has no data rows")
    groups = defaultdict(dict)
    run_ids, versions = set(), set()
    for row in outputs:
        identity, level = row["function_id"], int(row["minlevel"])
        if identity not in labels or identity in groups[level] or level not in range(6):
            raise ValueError("Unknown/duplicate function ID or invalid minlevel in outputs")
        status = row["status"]
        if status not in VALID_STATUSES | ERROR_STATUSES:
            raise ValueError("Unknown run status")
        if status in VALID_STATUSES:
            count = int(row["warning_count"])
            if row["exit_code"] != "0" or count < 0 or (status == "valid_zero") != (count == 0):
                raise ValueError("Valid-run status conflicts with warning count or exit code")
        groups[level][identity] = status
        run_ids.add(row["run_id"])
        versions.add(row["tool_version"])
    if not groups or len(run_ids) != 1 or len(versions) != 1 or "" in run_ids or "" in versions:
        raise ValueError("Outputs must contain one nonempty run and one tool version")
    result = []
    for level, statuses in sorted(groups.items()):
        if set(statuses) != set(labels):
            raise ValueError("Each minlevel must contain exactly the ground-truth function IDs")
        valid = {identity for identity, state in statuses.items() if state in VALID_STATUSES}
        zero = {identity for identity, state in statuses.items() if state == "valid_zero"}
        total, valid_n, zero_n = len(labels), len(valid), len(zero)
        for cwe in sorted(set().union(*labels.values()), key=lambda s: int(s[4:])):
            members = {identity for identity, values in labels.items() if cwe in values}
            n_g, n_valid_g, m_g = len(members), len(members & valid), len(members & zero)
            p_all = n_g / total
            p_zero = m_g / zero_n if zero_n else None
            p_valid = n_valid_g / valid_n if valid_n else None
            result.append({"minlevel": level, "cwe_id": cwe, "N": total, "N_valid": valid_n, "execution_failures": total - valid_n, "M": zero_n, "n_g": n_g, "n_valid_g": n_valid_g, "m_g": m_g, "p_all": p_all, "p_zero": p_zero if p_zero is not None else "", "delta_pp": 100 * (p_zero - p_all) if p_zero is not None else "", "p_valid": p_valid if p_valid is not None else "", "delta_valid_pp": 100 * (p_zero - p_valid) if p_zero is not None and p_valid is not None else "", "zero_rate_g": m_g / n_g})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ground-truth", type=Path, required=True)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.resolve() in {args.ground_truth.resolve(), args.input.resolve()}:
        raise ValueError("Summary cannot overwrite either input")
    result = calculate(read_rows(args.ground_truth, TRUTH_FIELDS), read_rows(args.input, OUTPUT_FIELDS))
    write_csv(args.output, SUMMARY_FIELDS, result)
    print(f"Saved {len(result)} descriptive rows to {args.output}; undefined values are blank.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
