
def create_plan():

    tasks = [
        "identify_student",
        "retrieve_transcript",
        "retrieve_course",
        "retrieve_policy",
        "check_prerequisites",
        "check_restrictions",
        "check_availability",
        "determine_eligibility",
        "generate_response"
    ]

    return tasks


def forward_planning(student, course, prerequisites):

    print("\nFORWARD PLANNING")

    print("Current student:", student["name"])

    print("Checking prerequisite completion...")

    if not prerequisites["passed"]:
        return False

    print("Checking registration hold...")

    if student["registration_hold"]:
        return False

    print("Checking course availability...")

    if not course["available"]:
        return False

    return True


def backward_planning():

    conditions = [
        "prerequisites_completed",
        "no_registration_hold",
        "course_available"
    ]

    print("\nBACKWARD PLANNING")

    print("Goal: Student eligible for registration")

    for condition in conditions:
        print("Required:", condition)

    return conditions
