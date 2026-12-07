"""Tuition fee estimator for UIU students.

Usage:
    python3 tuition.py

Estimates one trimester's bill from credits, per-credit fee, waiver
and retakes. Waiver applies to the credit fee only, not the trimester fee.
First retake of a course is 50% off its credit fee.
"""

TRIMESTER_FEE = 6500
BPHARM_SEMESTER_FEE = 9750
REGISTRATION_PAYMENT = 20000


def estimate_tuition(credits, per_credit=6500, waiver_percent=0,
                     retake_credits=0, is_bpharm=False):
    """Return a dict with the fee breakdown in Taka."""
    trimester_fee = BPHARM_SEMESTER_FEE if is_bpharm else TRIMESTER_FEE
    new_credits = max(0, credits - retake_credits)
    credit_fee = new_credits * per_credit + retake_credits * per_credit * 0.5
    waiver = credit_fee * waiver_percent / 100
    total = trimester_fee + credit_fee - waiver
    return {
        "trimester_fee": trimester_fee,
        "credit_fee": round(credit_fee),
        "waiver": round(waiver),
        "total": round(total),
        "at_registration": min(REGISTRATION_PAYMENT, round(total)),
        "remaining": round(total) - min(REGISTRATION_PAYMENT, round(total)),
    }


def main():
    print("UIU Tuition Estimator (Taka)")
    print("Per-credit: 6500 current batches, 5525 Fall 2023 CSE, 5000 older.\n")
    try:
        credits = float(input("Total credits this trimester: "))
        per_credit = float(input("Per-credit fee [6500]: ") or 6500)
        waiver = float(input("Waiver % (0 / 25 / 50) [0]: ") or 0)
        retake = float(input("Retake credits (first retake = 50% off) [0]: ") or 0)
    except ValueError:
        print("Please enter numbers only.")
        return
    result = estimate_tuition(credits, per_credit, waiver, retake)
    print(f"\nTrimester fee:  Tk {result['trimester_fee']:,}")
    print(f"Credit fee:     Tk {result['credit_fee']:,}")
    print(f"Waiver:        -Tk {result['waiver']:,}")
    print(f"Total:          Tk {result['total']:,}")
    print(f"At registration: Tk {result['at_registration']:,}")
    print(f"Remaining:      Tk {result['remaining']:,}")


if __name__ == "__main__":
    main()
