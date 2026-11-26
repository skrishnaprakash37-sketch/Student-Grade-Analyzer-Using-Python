# Student Grade Analyzer

A beginner-friendly Python command-line app that collects subject marks and
prints a student's total, average, letter grade, and pass/fail result.

## Run

Use Python 3.10 or later:

```text
python grade_analyzer.py
```

Enter the number of subjects, then each subject name and mark from 0 to 100.
The app validates input and prevents duplicate subject names.

## Grading rules

- Each subject is marked out of 100.
- A mark below 40 in any subject means the overall result is **FAIL**.
- The letter grade is based on the average: A (90+), B (80+), C (70+),
  D (60+), and F (below 60).

## Run tests

```text
python -m unittest -v
```
