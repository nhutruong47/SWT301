# Research Gap Analysis

**Updated:** 15/12/2026

## 1. Research Question

### 1.1. Main Research Question

**Vietnamese:**

Flawfinder bỏ sót những nhóm CWE nào trên bộ dữ liệu Big-Vul?

**English:**

Which CWE groups does Flawfinder miss on the Big-Vul dataset?

### 1.2. Extended Research Question

In a fixed sample of 100 vulnerable C/C++ functions from Big-Vul, how are CWE groups distributed among functions for which Flawfinder reports no matching warning, and which CWE groups exhibit higher miss rates?

The extended question focuses on two measurements:

1. CWE prevalence among the functions missed by Flawfinder.
2. CWE-specific miss rate, calculated as the number of missed functions in a CWE group divided by the total number of vulnerable functions belonging to that group.

## 2. PICO Framework

| Component | Definition |
|---|---|
| Population (P) | 100 vulnerable C/C++ functions selected from Big-Vul, using `func_before`, `vul = 1`, and published CWE labels. |
| Intervention (I) | Flawfinder running with the default risk-level configuration (0). |
| Comparison (C) | Functions with matching Flawfinder warnings versus functions without matching warnings; the overall sample provides the reference distribution. |
| Outcome (O) | CWE-specific missed-vulnerability distribution, prevalence, and miss rate. |

## 3. Evidence Overview

The current evidence base contains 17 included studies:

- 13 studies from the primary search.
- 4 studies from forward snowballing.
- Publication years range from 2015 to 2026.

Near-RQ assessments are based primarily on available abstracts, metadata, and the Evidence Table. They should not be interpreted as proof that all 17 studies have been fully examined.

### 3.1. Near-RQ Distribution

| Near-RQ Coverage | Number of Studies |
|---|---:|
| 2/4 PICO elements | 3 |
| 3/4 PICO elements | 14 |
| 4/4 PICO elements | 0 |
| **Total** | **17** |

The evidence base contains related studies covering individual PICO elements, but no study has been identified that addresses all four elements according to the registered research design.

### 3.2. Evidence by PICO Element

| Element | Existing Evidence | Remaining Gap |
|---|---|---|
| P – Population | Big-Vul, large-scale C/C++ vulnerability datasets, Juliet, and real-world C/C++ projects. | No identified study uses the exact fixed sample of 100 Big-Vul functions defined in this research. |
| I – Intervention | Flawfinder, Cppcheck, SAST, static taint analysis, pointer analysis, and symbolic execution. | PRI01 evaluates Flawfinder on Big-Vul, but its main focus is identifier normalization and overall detection performance. |
| C – Comparison | Existing studies compare tools, detection techniques, or overall detection effectiveness. | No identified study compares CWE-specific missed cases against detected cases using the proposed Big-Vul sample. |
| O – Outcome | Accuracy, Precision, Recall, F1-score, Detection Rate, and False Negatives. | No identified study reports the CWE-specific distribution and miss rates of Flawfinder on the proposed sample. |

## 4. Identified Research Gaps

### 4.1. Main Gap – Outcome / Measurement Gap

**Lack of CWE-Specific False Negative Distribution Analysis for Flawfinder on Big-Vul.**

Previous studies have evaluated vulnerability detection tools using general performance metrics, including Accuracy, Precision, Recall, F1-score, and Detection Rate.

However, these aggregate metrics do not directly explain which vulnerability categories are more frequently missed by a particular tool.

The most relevant study is:

**PRI01 – Impact of Identifier Normalization on Vulnerability Detection Techniques (2025).**

According to its abstract, this study:

- Uses the Big-Vul dataset containing C/C++ vulnerabilities.
- Evaluates Static Application Security Testing (SAST), Machine Learning, and Large Language Models.
- Includes Flawfinder and Cppcheck among the evaluated SAST tools.
- Reports limited effectiveness for Flawfinder and Cppcheck, with F1-scores around 0.1.
- Investigates the impact of identifier normalization on vulnerability detection.

This study establishes an important foundation for the current research because it already evaluates Flawfinder on Big-Vul.

Nevertheless, its primary focus is the impact of identifier normalization and the overall performance of detection techniques.

Based on the evidence currently available, it does not report:

1. The distribution of CWE groups among vulnerable functions that receive no matching Flawfinder warning.
2. The number and percentage of missed functions for each CWE group.
3. Whether particular CWE groups have higher miss rates than other groups.

Therefore, the current study proposes to extend this research direction by examining the composition and distribution of Flawfinder's missed vulnerabilities at the CWE-group level.

**Why this gap matters:**

An overall F1-score indicates the general detection performance of a tool but does not identify the vulnerability categories associated with its missed cases.

CWE-specific analysis can provide more detailed evidence about the limitations of Flawfinder and help identify categories that deserve additional attention during vulnerability assessment.

### 4.2. Supporting Gap 1 – Intervention Gap

Previous studies have evaluated different Static Analysis techniques and tools for C/C++ vulnerability detection.

For example:

- PRI01 evaluates Flawfinder and Cppcheck on Big-Vul.
- PRI03 evaluates Cppcheck for Buffer Overflow detection.
- PRI08 uses pointer analysis for Use-After-Free detection.
- PRI09 investigates the accuracy and completeness of static taint analysis.
- FW03 evaluates SparrowHawk for memory-safety flaw detection.
- FW04 investigates ownership-based static memory-safety analysis for C.

These studies demonstrate the relevance of static analysis in identifying software vulnerabilities.

However, most studies use different tools, techniques, or vulnerability categories.

PRI01 is the closest match because it directly evaluates Flawfinder on Big-Vul. Nevertheless, it does not address the proposed CWE-specific missed-vulnerability analysis in the evidence currently available.

The current research therefore focuses on Flawfinder rather than proposing another general comparison of Static Analysis tools.

### 4.3. Supporting Gap 2 – Comparison Gap

Existing studies commonly compare:

- Different vulnerability detection tools.
- Static Analysis and other detection techniques.
- Detection accuracy across benchmark datasets.
- Detection rates and false-positive results.

For example:

- PRI01 compares SAST, ML, and LLM-based approaches.
- PRI03 evaluates the Buffer Overflow detection capability of Cppcheck.
- PRI07 evaluates static memory-safety analysis on Juliet.
- PRI09 focuses on improving the accuracy and completeness of static taint analysis.

However, no study identified in the current evidence set reports the proposed comparison between:

1. Vulnerable functions with matching Flawfinder warnings.
2. Vulnerable functions without matching Flawfinder warnings.
3. The distribution of CWE groups across these two subsets.

The proposed comparison allows the research to investigate whether the probability of missing a vulnerable function is associated with its CWE group.

### 4.4. Supporting Gap 3 – Population / Dataset Gap

Previous research has used several datasets and source-code collections.

Examples include:

- Big-Vul.
- Juliet.
- Large-scale open-source C/C++ vulnerability datasets.
- Real-world C/C++ projects.

PRI02 presents a dataset of 5,214 vulnerabilities collected from five large open-source projects: Mozilla, Linux Kernel, Xen, httpd, and Glibc.

PRI01 directly uses Big-Vul to evaluate vulnerability detection techniques.

Nevertheless, the current evidence does not identify a study that uses the exact fixed sample of 100 vulnerable functions and applies the proposed CWE-specific missed-vulnerability analysis.

The dataset gap is therefore related to the specific sampling and analytical design rather than the absence of Big-Vul research.

## 5. Why the Main Gap Was Selected

The Outcome / Measurement Gap was selected as the primary research gap for three reasons.

### Reason 1 – Strong Connection to Existing Research

PRI01 already evaluates Flawfinder on Big-Vul and reports limited detection effectiveness.

This provides a direct foundation for investigating the tool's missed cases rather than repeating a general detection-performance evaluation.

### Reason 2 – Existing Metrics Do Not Fully Answer the RQ

Metrics such as F1-score, Accuracy, and Recall summarize overall performance.

However, they do not independently reveal the distribution of missed vulnerabilities across CWE groups.

The proposed research adds a more detailed analysis at the vulnerability-category level.

### Reason 3 – Measurable Experimental Contribution

The proposed gap can be investigated using a fixed dataset and clearly defined measurements:

- Number of vulnerable functions per CWE group.
- Number of missed functions per CWE group.
- Prevalence of each CWE group among missed functions.
- CWE-specific miss rate.
- Comparison between missed and detected functions.

These measurements make the research gap experimentally testable.

## 6. Proposed Research Contribution

The study proposes an extension of previous work through CWE-specific analysis of Flawfinder's missed vulnerabilities on Big-Vul.

The experimental design consists of:

1. Select and freeze a sample of 100 vulnerable C/C++ functions from Big-Vul.
2. Extract the vulnerable source code using `func_before`.
3. Retrieve the published vulnerability labels and CWE identifiers.
4. Execute Flawfinder using the default risk-level configuration (0).
5. Map Flawfinder warnings to the corresponding functions and vulnerability categories using a predefined matching rule.
6. Identify functions without matching warnings.
7. Calculate the prevalence of each CWE group among missed functions.
8. Calculate the miss rate for each CWE group.
9. Compare missed and detected functions to identify differences between CWE groups.
10. Examine representative missed functions to identify common source-code characteristics.

### Proposed Metrics

| Metric | Definition |
|---|---|
| Total functions per CWE | Number of vulnerable functions belonging to a CWE group. |
| Missed functions per CWE | Number of functions in that CWE group without a matching Flawfinder warning. |
| CWE prevalence among missed functions | Missed functions in a CWE group / Total missed functions × 100%. |
| CWE-specific miss rate | Missed functions in a CWE group / Total vulnerable functions in that CWE group × 100%. |
| Detection rate per CWE | Detected functions in a CWE group / Total vulnerable functions in that CWE group × 100%. |

## 7. Statistical Analysis

The proposed comparison should distinguish between two different measurements:

**A. Descriptive analysis**

Report the prevalence of each CWE group among all missed functions.

This answers:

Which CWE groups account for the largest proportion of Flawfinder's missed cases?

**B. Comparative analysis**

Compare missed and detected functions within each CWE group.

For each CWE group, construct a 2×2 contingency table:

| | Missed | Detected |
|---|---:|---:|
| Target CWE group | a | b |
| Other CWE groups | c | d |

Fisher's exact test can be used to investigate whether membership in a particular CWE group is associated with being missed by Flawfinder.

Apply Holm correction when performing multiple comparisons.

Only perform inferential testing for groups satisfying the predefined minimum sample-size requirement of five functions. Report the actual counts alongside percentages.

The descriptive prevalence among missed functions and the CWE-specific miss rate should not be treated as interchangeable metrics.

## 8. Limitations and Threats to Validity

- Big-Vul contains vulnerable source-code functions and may not provide complete project-level build contexts.
- Flawfinder may behave differently when analyzing isolated code fragments compared with complete source files.
- The definition of a missed vulnerability depends on the warning-to-vulnerability matching rule.
- A warning on a function does not necessarily mean that the specific vulnerability represented by its CWE label has been detected.
- Some CWE groups may have insufficient sample sizes for statistical testing.
- The results depend on the dataset version, sampling strategy, and Flawfinder configuration.
- The absence of a matching warning should be interpreted as a tool-level missed case under the operational definition, not proof that every vulnerability instance is undetectable by the tool.
- The current research gap is limited to the 17 included studies and the evidence collected so far. It does not establish that no similar study exists elsewhere.

## 9. Preliminary Gap Conclusion

The current evidence base demonstrates that static analysis and vulnerability detection in C/C++ have been widely investigated.

In particular, PRI01 has already evaluated Flawfinder on Big-Vul and reported limited overall detection effectiveness.

Other included studies investigate different static analysis techniques, vulnerability categories, and detection metrics.

However, the current evidence set does not identify a study that specifically investigates the CWE-group distribution and CWE-specific miss rates of vulnerable functions receiving no matching Flawfinder warnings on the proposed Big-Vul sample.

Therefore, the primary research gap is identified as an **Outcome / Measurement Gap**, supported by additional Intervention and Comparison gaps.

The proposed study is classified as an **Extension** because it builds on existing vulnerability detection research and adds a more detailed investigation of the vulnerability categories associated with missed cases.

The final claim of novelty should be confirmed after full-text verification and an additional literature search using CWE-specific false-negative and Flawfinder-related search terms.
