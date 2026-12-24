# Excel & CSV Merger & Cleaner

A Python script that merges multiple `.csv` and `.xlsx` files from a folder, normalizes column names, removes exact duplicates, and exports a clean Excel/CSV output.

## Features
- Merges all `.csv` and `.xlsx` files inside `input_files/`.
- Adds a `source_file` column to track where each row came from.
- Standardizes column names (lowercase, trimmed, underscores instead of spaces).
- Removes exact duplicate rows.
- Exports the result to `cleaned_output.xlsx`.

## Requirements
- Python 3.x
- `pandas`
- `openpyxl`

Install dependencies with:
```bash
pip install -r requirements.txt
