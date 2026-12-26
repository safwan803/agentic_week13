
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent / "data"


def load_data(filename):
    file_path = BASE_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_student_record(student_id):
    students = load_data("students.json")
    return students.get(student_id)


def get_course_record(course_id):
    courses = load_data("courses.json")
    return courses.get(course_id)


def get_all_courses():
    return load_data("courses.json")


def get_registration_policy():
    return load_data("policies.json")


if __name__ == "__main__":

    print("Student:", get_student_record("S101"))
    print("Course:", get_course_record("CS401"))
    print("Policies:", get_registration_policy())
