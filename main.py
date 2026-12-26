
import asyncio

from mcp_client import get_registration_data

from planner import (
    create_plan,
    forward_planning,
    backward_planning
)

from replanning import replan


async def registration_agent(student_id, course_id):

    print("\n================================")
    print("STUDENT FACILITATION AGENT")
    print("================================")

    # Step 1: Connect with MCP services
    print("\nConnecting to MCP services...")

    try:
        data = await get_registration_data(
            student_id,
            course_id
        )
    except Exception as error:
        return f"MCP connection error: {error}"

    student = data["student"]
    course = data["course"]
    policy = data["policy"]
    prerequisites = data["prerequisites"]

    # Step 2: Validate records
    if "error" in student:
        return student["error"]

    if "error" in course:
        return course["error"]

    if "error" in prerequisites:
        return prerequisites["error"]

    # Step 3: Display planning workflow
    print("\nPLANNING WORKFLOW")

    for task in create_plan():
        print("Executing:", task)

    # Step 4: Display retrieved information
    print("\nSTUDENT:", student)
    print("\nCOURSE:", course)
    print("\nPOLICY:", policy)

    # Step 5: Check prerequisites
    print("\nCHECKING PREREQUISITES")

    if not prerequisites["passed"]:

        return (
            "Not eligible. Missing prerequisites: "
            f"{prerequisites['missing_courses']}"
        )

    print("Prerequisites completed.")

    # Step 6: Check registration restrictions
    print("\nCHECKING REGISTRATION RESTRICTIONS")

    if student["registration_hold"]:

        return (
            "Registration blocked due to "
            "an administrative hold."
        )

    print("No registration hold.")

    # Step 7: Check availability
    print("\nCHECKING COURSE AVAILABILITY")

    if not course["available"]:

        print("Requested course is unavailable.")

        alternatives = replan(student, course)

        if alternatives:
            return (
                "Course unavailable. "
                f"Recommended alternatives: {alternatives}"
            )

        return "Course unavailable. No suitable alternatives found."

    print("Course is available.")

    # Step 8: Determine eligibility
    print("\nDETERMINING ELIGIBILITY")

    eligible = forward_planning(
        student,
        course,
        prerequisites
    )

    # Backward planning
    backward_planning()

    # Step 9: Generate response
    if eligible:

        return (
            f"{student['name']} is eligible "
            f"for registration in {course_id}."
        )

    return "Student is not eligible for registration."


# Run the agent
async def main():

    test_cases = [
        ("S101", "CS401"),
        ("S102", "CS401"),
        ("S103", "CS401"),
        ("S104", "CS402")
    ]

    for student_id, course_id in test_cases:

        print("\n\n================================")
        print("TEST:", student_id, course_id)
        print("================================")

        result = await registration_agent(
            student_id,
            course_id
        )

        print("\nFINAL RESULT:")
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
