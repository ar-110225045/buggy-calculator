# Changes Summary

Report of all changes made to the `buggy-calculator` repository on 30 Nov 2026.

## Purpose

A small practice repository created with one deliberate math bug and several deliberate spelling mistakes in the README. Both were then corrected.

## Commit history

| # | Commit | Message | What changed |
|---|--------|---------|--------------|
| 1 | ee32a8f | Add calculator.py | Added `calculator.py` with a deliberate math bug |
| 2 | c2e777a | Create README for Buggy Calculator project | Added `README.md` with 11 deliberate spelling mistakes |
| 3 | 47c61ac | Fix average calculation (divide by len, not len + 1) | Fixed the math bug in `calculator.py` |
| 4 | 188422a | Fix typos and improve README clarity | Corrected all spelling mistakes in `README.md` |

## Math bug in calculator.py

- Buggy line: `return total / (len(numbers) + 1)`
- Fixed line: `return total / len(numbers)`
- Effect: for `[2, 4, 6, 8]` the buggy version returned 4.0 (20 / 5) instead of the correct 5.0 (20 / 4).

## Spelling corrections in README.md

| Mistake | Correction |
|---------|------------|
| Calculater | Calculator |
| simpel | simple |
| calcualtes | calculates |
| avrage (3 times) | average |
| Instal | Install |
| computr | computer |
| Compair | Compare |
| Expeted | Expected |
| Contribuiting | Contributing |
| mistaks | mistakes |

## Current state

- `calculator.py`: correct, prints 5.0 for the sample list.
- `README.md`: no known spelling mistakes.
- `CHANGES_SUMMARY.md`: this report, added in a fifth commit.

## Note

The earlier buggy versions remain visible in the commit history (commits 1 and 2).
