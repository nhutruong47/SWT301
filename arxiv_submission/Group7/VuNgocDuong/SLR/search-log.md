# Search Log

## Database

- Database: arXiv
- Search date: 2026-12-11 (UTC timestamp recorded in the source workbook)
- Search type: arXiv advanced search pages and an API fallback for one query

## Search Records

| Search ID | Search Description | Database | Retrieved At (UTC) | Parsed Result Occurrences | Expected | Method / Notes |
|---|---|---|---|---:|---:|---|
| A01 | Flawfinder | arXiv | 2026-12-11T07:52:36+00:00 | 2 | 2 | HTML search results page (arXiv reported 2 results for this query; start=0). |
| A02 | static analysis AND CWE | arXiv | 2026-12-11T07:52:36+00:00 | 45 | 45 | HTML search results page (arXiv reported 45 results for this query; start=0). |
| A03-P1 | Vulnerability detection C/C++ (page 1) | arXiv | 2026-12-11T07:52:36+00:00 | 200 | 200 | HTML search results page (arXiv reported 258 results for this query; start=0). |
| A03-P2 | Vulnerability detection C/C++ (page 2) | arXiv | 2026-12-11T07:52:36+00:00 | 58 | 58 | HTML search results page (arXiv reported 258 results for this query; start=200). |
| A04 | False negative vulnerability | arXiv | 2026-12-11T07:52:36+00:00 | 119 | 149 | FALLBACK: arXiv API (the result count may differ slightly from the search page). |

## Exact Search URLs

### A01 — Flawfinder

- URL: https://arxiv.org/search/advanced?advanced=&terms-0-operator=AND&terms-0-term=Flawfinder&terms-0-field=abstract&classification-physics_archives=all&classification-include_cross_list=include&date-filter_by=all_dates&date-year=&date-from_date=&date-to_date=&date-date_type=submitted_date&abstracts=show&order=-announced_date_first&size=50&start=0
- Notes: HTML search results page (arXiv reported 2 results for this query; start=0).

### A02 — static analysis AND CWE

- URL: https://arxiv.org/search/advanced?advanced=&terms-0-operator=AND&terms-0-term=static+analysis&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=CWE&terms-1-field=abstract&classification-physics_archives=all&classification-include_cross_list=include&date-filter_by=all_dates&date-year=&date-from_date=&date-to_date=&date-date_type=submitted_date&abstracts=show&order=-announced_date_first&size=50&start=0
- Notes: HTML search results page (arXiv reported 45 results for this query; start=0).

### A03-P1 — Vulnerability detection C/C++ (page 1)

- URL: https://arxiv.org/search/advanced?advanced=&terms-0-operator=AND&terms-0-term=Vulnerability+detection+C%2FC%2B%2B&terms-0-field=abstract&classification-physics_archives=all&classification-include_cross_list=include&date-filter_by=all_dates&date-year=&date-from_date=&date-to_date=&date-date_type=submitted_date&abstracts=show&order=-announced_date_first&size=50&start=0
- Notes: HTML search results page (arXiv reported 258 results for this query; start=0).

### A03-P2 — Vulnerability detection C/C++ (page 2)

- URL: https://arxiv.org/search/advanced?advanced=&terms-0-operator=AND&terms-0-term=Vulnerability+detection+C%2FC%2B%2B&terms-0-field=abstract&classification-physics_archives=all&classification-include_cross_list=include&date-filter_by=all_dates&date-year=&date-from_date=&date-to_date=&date-date_type=submitted_date&abstracts=show&order=-announced_date_first&size=50&start=200
- Notes: HTML search results page (arXiv reported 258 results for this query; start=200).

### A04 — False negative vulnerability

- URL: https://arxiv.org/search/advanced?advanced=&terms-0-operator=AND&terms-0-term=False+negative+vulnerability&terms-0-field=abstract&classification-physics_archives=all&classification-include_cross_list=include&date-filter_by=all_dates&date-year=&date-from_date=&date-to_date=&date-date_type=submitted_date&abstracts=show&order=-announced_date_first&size=50&start=0
- Notes: FALLBACK: arXiv API (the result count may differ slightly from the search page).

## Reconciliation Notes

- Parsed result occurrences recorded in the source log: 424.
- Expected occurrences recorded in the source log: 454.
- The source workbook reports 412 unique arXiv IDs after deduplication. The 01_all_records export retains repeated search occurrences.
- The source log contains a discrepancy between parsed and expected counts for the fallback query. This has been preserved and flagged rather than silently corrected; verify the original arXiv query before reporting final PRISMA counts.
