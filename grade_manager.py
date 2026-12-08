from typing import TypedDict


class StudentRecord(TypedDict):
    name: str
    mark: float


def get_grade(mark: float) -> str:
    """Return the letter grade for a mark on a 0-100 inclusive scale."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def format_number(value: float) -> str:
    """Format whole numbers cleanly while keeping decimals when needed."""
    return f"{value:.2f}".rstrip("0").rstrip(".")


def prompt_name() -> str:
    """Prompt for a non-empty student name without crashing on bad input."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Invalid name: name cannot be empty.")


def prompt_mark() -> float:
    """Prompt for a numeric mark between 0 and 100 inclusive."""
    while True:
        raw_mark = input("Enter mark (0-100): ").strip()
        try:
            mark = float(raw_mark)
        except ValueError:
            print("Invalid mark: please enter a valid number (e.g., 85 or 72.5).")
            continue

        if mark < 0 or mark > 100:
            print("Invalid mark: mark must be between 0 and 100.")
            continue

        return mark


def add_student(students: list[StudentRecord]) -> None:
    """Collect a student's name and mark and append to the records list."""
    name = prompt_name()
    mark = prompt_mark()
    students.append({"name": name, "mark": mark})
    grade = get_grade(mark)
    print(f"Added {name} with mark {format_number(mark)} (Grade: {grade}).")


def print_summary(students: list[StudentRecord]) -> None:
    """Print a neatly aligned grade table along with class summary stats."""
    if not students:
        print("\nNo students recorded yet. Choose 'add' to enter student marks.")
        return

    rows = [
        (entry["name"], format_number(entry["mark"]), get_grade(entry["mark"]))
        for entry in students
    ]

    name_width = max(len("Name"), *(len(r[0]) for r in rows))
    mark_width = max(len("Mark"), *(len(r[1]) for r in rows))
    grade_width = max(len("Grade"), *(len(r[2]) for r in rows))

    header = f"{'Name':<{name_width}}  {'Mark':>{mark_width}}  {'Grade':^{grade_width}}"
    separator = "-" * len(header)

    print("\n" + header)
    print(separator)
    for name, mark_str, grade in rows:
        print(f"{name:<{name_width}}  {mark_str:>{mark_width}}  {grade:^{grade_width}}")
    print(separator)

    marks = [entry["mark"] for entry in students]
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Students count : {len(students)}")
    print(f"Class average  : {format_number(average)}")
    print(f"Highest mark   : {format_number(highest)}")
    print(f"Lowest mark    : {format_number(lowest)}")


def main() -> None:
    # A list of dictionaries preserves entry order, allows any number of students,
    # and keeps each student's name and mark paired together clearly.
    students: list[StudentRecord] = []

    print("Student Grade Manager")
    print("Commands: add | show | quit")

    while True:
        try:
            choice = input("\nChoose an action (add, show, quit): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Student Grade Manager. Goodbye!")
            break

        if choice in {"add", "a"}:
            add_student(students)
        elif choice in {"show", "s"}:
            print_summary(students)
        elif choice in {"quit", "q", "exit"}:
            print("Goodbye!")
            break
        else:
            print("Invalid option: please type 'add', 'show', or 'quit'.")


if __name__ == "__main__":
    main()