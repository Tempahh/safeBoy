# Safe Value Checker

A small Python utility that reads number sequences from a text file and prints the sequences that are considered **safe**.

## Overview

The script processes each line in `safe_values.txt`, checks whether the sequence is valid, and prints:

- Total number of safe values found
- The safe sequences themselves

This project is useful for practicing file handling, list processing, and validation logic in Python.

## How the code works

The main logic is in `main.py`:

- `read_safe_values(file_path)`
  - Opens the input file
  - Reads each line
  - Calls `is_safe_value(...)` for validation
  - Collects valid lines into a list
  - Prints total count and returns the safe list

- `is_safe_value(value)`
  - Splits each line into integers
  - Computes adjacent differences
  - Marks a sequence as safe only when:
    - Every adjacent difference has absolute value `1`, `2`, or `3`
    - The sequence is strictly monotonic (all increasing or all decreasing)

- `main()`
  - Sets the input file path
  - Runs the validation flow
  - Prints all safe sequences

## Safety rules

A sequence is **safe** when all conditions below are true:

1. It contains at least 2 numbers.
2. Every adjacent step is `+1`, `+2`, `+3` or `-1`, `-2`, `-3`.
3. The direction never changes (fully increasing or fully decreasing).

Examples:

- Safe: `7 6 4 2 1`
- Not safe: `1 3 2 4 5` (changes direction)

## Project structure

```text
safeBoy/
|-- main.py
|-- safe_values.txt
|-- README.md
`-- .gitignore
```

## Requirements

- Python 3.10+ (3.11+ recommended)
- Windows PowerShell (or any terminal)

## Setup

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```
2. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

## Usage

Run the script from the project root:

```powershell
python .\main.py
```

If you want to run with explicit interpreter path:

```powershell
& C:/Users/{username}/Documents/safeBoy/.venv/Scripts/python.exe C:/Users/{username}/Documents/safeBoy/main.py
```

## Input format

- File: `safe_values.txt`
- One sequence per line
- Numbers separated by spaces

Example:

```text
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
```

## Output format

```text
Total number of safe values found: <N>
Safe values:
<safe line 1>
<safe line 2>
...
```

## Configuration note

`main.py` currently uses a hardcoded absolute file path:

```python
file_path = r'C:\Users\chinedu.orjiogo\Documents\safeBoy\safe_values.txt'
```

If you move this project to another machine or folder, update that path accordingly.

## Troubleshooting

- `ValueError: invalid literal for int() with base 10: ' '`
  - Cause: parsing characters instead of split tokens.
  - Fix: ensure `is_safe_value` splits each line with `value.split()` before integer conversion.

- `FileNotFoundError`
  - Cause: wrong `file_path` in `main.py`.
  - Fix: set `file_path` to the correct location of `safe_values.txt`.
