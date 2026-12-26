
from environment import get_all_courses


def replan(student, course):

    print("\nREPLANNING STARTED")

    if course["available"]:
        return []

    print("Original course is unavailable.")

    alternatives = []
    all_courses = get_all_courses()

    for course_id, alternative in all_courses.items():

        if not alternative["available"]:
            continue

        if alternative["name"] == course["name"]:
            continue

        missing = [
            prerequisite
            for prerequisite in alternative["prerequisites"]
            if prerequisite not in student["completed_courses"]
        ]

        if not missing:
            alternatives.append(course_id)

    print("Available alternatives:", alternatives)

    return alternatives
