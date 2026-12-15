# arXiv SLR Submission Package

## Contents

| File | Description |
|---|---|
| `01_all_records.csv` | All retrieved arXiv search occurrences; duplicates retained. |
| `02_after_screening_v1.csv` | Deduplicated records with title/abstract screening decisions. |
| `03_final_included.csv` | Final full-text included studies; currently header-only pending full-text assessment. |
| `search-log.md` | Search sources, dates, query descriptions, URLs, and count notes. |
| `prisma-flow.md` | PRISMA-style flow counts derived from the workbook. |
| `evidence-table.csv` | Evidence extraction template pre-populated with title/abstract INCLUDE candidates. |
| `evidence-table.md` | Evidence extraction instructions and status. |
| `papers/` | Directory for eligible full-text PDFs. |

## Important Screening Status

- Title/abstract decisions: 148 INCLUDE, 263 EXCLUDE, 1 UNSURE.
- All records currently have `NOT ASSESSED` as the full-text decision.
- Therefore, no study is represented as finally included yet.

## Reproducibility and Data Quality Notes

- The workbook supplied the search results and screening data. The original search script was not supplied and is not fabricated in this package.
- Search-log totals contain a mismatch for one fallback query; see `search-log.md` and `prisma-flow.md`.
- The source workbook's original abstracts, titles, author names, DOI values, and URLs are retained as source metadata.
- All package documentation and screening rationale are in English. Bibliographic metadata and abstracts remain in their original publication language.
