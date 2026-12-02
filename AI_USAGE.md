# AI Usage Documentation

## How AI Was Used
AI was used during the improvement stage (between Commit 2 and Commit 3) to enhance the original working MVP version of IronLog:

1. **Optional Feature Implementation:** Added `estimate_one_rep_max(workouts)` using the Epley formula with 75%, 85%, and 90% training load targets, and `export_weekly_summary(workouts)` to generate and save `weekly_summary.txt`.
2. **Input Validation & Error Handling:** Added `prompt_date()` to validate `YYYY-MM-DD` dates (with a default to today's date), `prompt_non_negative()` to block negative numbers, and `OSError`/`KeyError` handling for CSV and text file I/O.
3. **Code Documentation & Formatting:** Added module and function docstrings and improved table alignment and number formatting.

## Verification
All functions were tested in PyCharm after AI improvements to confirm that adding, viewing, filtering, editing, deleting, calculating 1RM, and exporting summaries run without unhandled errors and persist accurately to `workouts.csv`.
