"""CGPA calculator for UIU students.

Usage:
    python3 cgpa.py

Enter courses as: credits grade  (e.g.  3 A-)
Type 'done' when finished. Also usable as a library:

    from cgpa import calculate_cgpa, required_next_cgpa
"""

GRADE_POINTS = {
    "A": 4.00, "A-": 3.67, "B+": 3.33, "B": 3.00, "B-": 2.67,
    "C+": 2.33, "C": 2.00, "C-": 1.67, "D+": 1.33, "D": 1.00, "F": 0.00,
}


def calculate_cgpa(courses):
    """courses: list of (credits, grade_point). Returns CGPA rounded to 2 dp."""
    total_credits = sum(c for c, _ in courses)
    if total_credits == 0:
        return 0.0
    total_points = sum(c * g for c, g in courses)
    return round(total_points / total_credits, 2)


def required_next_cgpa(current_cgpa, completed_credits, target_cgpa, next_credits):
    """CGPA needed next trimester (of next_credits) to reach target_cgpa."""
    if next_credits == 0:
        return None
    total_needed = target_cgpa * (completed_credits + next_credits)
    total_now = current_cgpa * completed_credits
    return round((total_needed - total_now) / next_credits, 2)


def main():
    print("UIU CGPA Calculator — enter courses as: credits grade  (e.g. 3 A-)")
    print("Grades: A, A-, B+, B, B-, C+, C, C-, D+, D, F. Type 'done' to finish.\n")
    courses = []
    while True:
        line = input("> ").strip()
        if line.lower() == "done":
            break
        try:
            credits_s, grade = line.split()
            credits = float(credits_s)
            grade = grade.upper()
            if grade not in GRADE_POINTS:
                print(f"  Unknown grade '{grade}'. Try again.")
                continue
            courses.append((credits, GRADE_POINTS[grade]))
        except ValueError:
            print("  Format: credits grade  (e.g. 3 A-)")
    if not courses:
        print("No courses entered.")
        return
    print(f"\nTotal credits: {sum(c for c, _ in courses):g}")
    print(f"Your CGPA: {calculate_cgpa(courses):.2f}")


if __name__ == "__main__":
    main()
