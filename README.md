# UIU Student Tools

Small, practical command-line tools for United International University (UIU) students — the same calculators that power the Student Hub in [ADDA](https://adda-uiu.vercel.app).

No account, no internet, no data leaves your computer. Run them with Python 3.

## Tools

- **CGPA Calculator** (`cgpa.py`) — CGPA from your courses, plus what CGPA you need next trimester to hit a target.
- **Tuition Fee Estimator** (`tuition.py`) — estimate a trimester's tuition from credits, per-credit fee, waiver, and retakes.

## Quick start

```bash
python3 cgpa.py
python3 tuition.py
```

Or import the functions in your own code:

```python
from cgpa import calculate_cgpa
from tuition import estimate_tuition

print(calculate_cgpa([(3, 4.0), (3, 3.67), (1, 3.33)]))
print(estimate_tuition(credits=12, per_credit=6500, waiver_percent=25))
```

## CGPA grades (UIU scale)

| Grade | Point |
|-------|-------|
| A | 4.00 |
| A- | 3.67 |
| B+ | 3.33 |
| B | 3.00 |
| B- | 2.67 |
| C+ | 2.33 |
| C | 2.00 |
| C- | 1.67 |
| D+ | 1.33 |
| D | 1.00 |
| F | 0.00 |

## Tuition notes

- Per-credit fee is locked to your admission batch: **Tk 6,500** for current batches, **Tk 5,525** for Fall 2023 CSE, older batches Tk 5,000. Use `--custom` if yours differs.
- Trimester fee: **Tk 6,500** (B.Pharm semester: Tk 9,750).
- Waiver (0/25/50%) applies to the credit fee only, not the trimester fee.
- First retake of a course is 50% off its credit fee.
- Tk 20,000 is paid at registration, the rest in installments.

These are estimates from publicly known UIU fee structures — always confirm the final bill with the UIU accounts office.

## License

MIT — see `LICENSE`.
