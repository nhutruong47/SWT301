# Crosscheck Report

## 1. General Information

| Item | Information |
|---|---|
| Original Extractor | Nguyen Hoang Kha |
| Student ID | SE192375 |
| Reviewer | Independent Reviewer |
| Database | ACM Digital Library |
| Total Papers | 87 |
| Required Papers to Check | 18 |
| Selected Papers | 17 |
| Additional Paper Required | ACM-000014 |
| Verified Full-text Papers | 3 |
| Verification Status | In progress |

## 2. Sampling

The Evidence Table contains 87 papers.

The required crosscheck sample is:

CEILING(87 × 20%) = 18 papers.

The existing blind sample contains 17 papers. One additional paper, ACM-000014, should be added to meet the minimum 20% requirement.

Priority papers with Near RQ >= 3/4:

| Paper ID | Paper | Near RQ |
|---|---|---|
| ACM-000369 | An Empirical Study of Rule-Based and Learning-Based Approaches for Static Application Security Testing | I/C/O |
| SB-0129 | Learning to Locate and Describe Vulnerabilities | P/I/C |
| SB-0202 | LineVul: A Transformer-based Line-Level Vulnerability Prediction | P/C/O |

## 3. Verified Crosscheck Results

### 3.1 ACM-000369

| Field | Original Value | Verified Value | Status |
|---|---|---|---|
| Paper | Roland Croft et al., 2021 | Matches full text | Match |
| Tool | Flawfinder, Cppcheck, RATS | Matches | Match |
| Dataset | OpenSSL, Wireshark, Linux, Juliet | Matches | Match |
| Sample Size | 2258; 3731; 34961; 200159 | Matches Table 1 | Match |
| Precision | OpenSSL: Flawfinder 0.455; Cppcheck 0.735 | Matches Table 2 | Match |
| Recall | OpenSSL: Flawfinder 0.732; Cppcheck 0.703 | Matches Table 2 | Match |
| Unit of Analysis | Function/warning | File-level | Discrepancy |

Resolution:
Change Unit of Analysis to "File-level classification / file-level warning aggregation".

### 3.2 SB-0129

| Field | Original Value | Verified Value | Status |
|---|---|---|---|
| Dataset | 10811 C/C++ Big-Vul functions | 10811 distinct functions after filtering | Match |
| Original Dataset Size | Not recorded in Sample Size | 11823 vulnerable functions | Missing |
| Tool | VulTeller, Joern, Flawfinder, Cppcheck | Matches | Match |
| Precision | Not extracted | Cppcheck 11.9%; Flawfinder 3.9% | Missing |
| Recall | Not extracted | Cppcheck 2.3%; Flawfinder 2.8% | Missing |
| F1-score | Cppcheck 3.6%; Flawfinder 2.2% | Matches Table II | Match |
| Unit of Analysis | Statement/line | Statement-level localization | Match |

Resolution:
- Add Precision and Recall to the Evidence Table.
- Set Sample Size to 10,811 distinct vulnerable C/C++ functions.
- Record the original Big-Vul size as 11,823 functions in the Dataset description.
- Keep the results identified as statement-level localization metrics.

### 3.3 SB-0202

| Field | Original Value | Verified Value | Status |
|---|---|---|---|
| Dataset | Big-Vul C/C++ | Matches | Match |
| Tool | LineVul, IVDetect, Cppcheck | Matches | Match |
| Precision | 0.97 | 0.97 | Match |
| Recall | 0.86 | 0.86 | Match |
| F1-score | 0.91 | 0.91 | Match |
| Unit of Analysis | Function and line | Function-level and line-level experiments | Match |
| CWE-specific Result | Not fully recorded | TPR 87% (367/424) across reported Top-25 CWE subset | Additional evidence |

Resolution:
Add the CWE-specific TPR result to Main Findings. Do not attribute LineVul's function-level P/R/F1 values to Cppcheck.

## 4. Discrepancy Summary

| Paper ID | Field | Issue | Proposed Resolution |
|---|---|---|---|
| ACM-000369 | Unit of Analysis | Function/warning instead of file-level | Correct to file-level |
| SB-0129 | Precision | Missing values | Add P values |
| SB-0129 | Recall | Missing values | Add R values |
| SB-0129 | Sample Size | Missing sample count | Add 10,811 |
| SB-0202 | Main Findings | CWE-specific TPR not fully recorded | Add 87% (367/424) |

## 5. Verification Progress

| Item | Count |
|---|---:|
| Required papers | 18 |
| Existing selected papers | 17 |
| Additional paper required | 1 |
| Full-text papers verified | 3 |
| Papers awaiting full-text verification | 15 |
| Issues identified for correction or completion | 5 |

The discrepancy rate has not been finalized because the remaining selected papers have not yet been independently verified.

## 6. Conclusion

The preliminary review identified several extraction issues.

ACM-000369 requires correction of its unit of analysis.

SB-0129 requires additional quantitative extraction, particularly Precision, Recall, and sample size.

SB-0202 has correctly recorded the main function-level Precision, Recall, and F1-score, but its CWE-specific TPR results should also be included in Main Findings.

The crosscheck is still in progress. The remaining 15 selected papers must be compared with their full-text PDFs before the final discrepancy rate and crosscheck status can be reported.
