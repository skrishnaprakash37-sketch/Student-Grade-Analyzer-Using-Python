"""Analyze a student's marks and display an academic performance report."""


PASS_MARK = 40
GRADE_THRESHOLDS = (
    (90, "A"),
    (80, "B"),
    (70, "C"),
    (60, "D"),
)


def get_grade(average: float) -> str:
    """Return a letter grade for an average mark out of 100."""
    for threshold, grade in GRADE_THRESHOLDS:
        if average >= threshold:
            return grade
    return "F"


def calculate_report(marks: dict[str, float]) -> dict[str, object]:
    """Calculate totals, average, grade, and pass status from subject marks."""
    if not marks:
        raise ValueError("At least one subject mark is required.")

    for subject, mark in marks.items():
        if not 0 <= mark <= 100:
            raise ValueError(f"Mark for {subject!r} must be between 0 and 100.")

    total = sum(marks.values())
    average = total / len(marks)
    failed_subjects = [
        subject for subject, mark in marks.items() if mark < PASS_MARK
    ]

    return {
        "total": total,
        "average": average,
        "grade": get_grade(average),
        "passed": not failed_subjects,
        "failed_subjects": failed_subjects,
    }


def read_subject_count() -> int:
    """Prompt until the user enters a positive number of subjects."""
    while True:
        try:
            count = int(input("How many subjects? "))
            if count > 0:
                return count
            print("Enter a number greater than zero.")
        except ValueError:
            print("Enter a whole number.")


def read_mark(subject: str) -> float:
    """Prompt until the user enters a valid mark for a subject."""
    while True:
        try:
            mark = float(input(f"Mark for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Enter a valid number.")


def run() -> None:
    """Collect marks interactively and print the student's report."""
    print("Student Grade Analyzer")
    marks: dict[str, float] = {}
    subject_count = read_subject_count()

    while len(marks) < subject_count:
        subject = input(f"Subject {len(marks) + 1} name: ").strip()
        if not subject:
            print("Subject name cannot be empty.")
            continue
        if subject in marks:
            print("That subject has already been entered.")
            continue
        marks[subject] = read_mark(subject)

    report = calculate_report(marks)
    print("\nPerformance Report")
    print("------------------")
    for subject, mark in marks.items():
        print(f"{subject}: {mark:g}/100")
    print(f"Total: {report['total']:g}/{len(marks) * 100}")
    print(f"Average: {report['average']:.2f}%")
    print(f"Grade: {report['grade']}")
    if report["passed"]:
        print("Result: PASS")
    else:
        failed_subjects = ", ".join(report["failed_subjects"])
        print(f"Result: FAIL (below {PASS_MARK} in {failed_subjects})")


if __name__ == "__main__":
    run()
