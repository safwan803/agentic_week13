
import json
from mcp.server.fastmcp import FastMCP

from environment import (
    get_student_record,
    get_course_record,
    get_registration_policy
)

mcp = FastMCP("UniversityServices")


@mcp.tool()
def get_student(student_id: str) -> str:
    """Retrieve student academic record."""

    student = get_student_record(student_id)

    if not student:
        return json.dumps({"error": "Student not found"})

    return json.dumps(student)


@mcp.tool()
def get_course(course_id: str) -> str:
    """Retrieve course information."""

    course = get_course_record(course_id)

    if not course:
        return json.dumps({"error": "Course not found"})

    return json.dumps(course)


@mcp.tool()
def get_policy() -> str:
    """Retrieve university registration policies."""

    return json.dumps(get_registration_policy())


@mcp.tool()
def check_prerequisites(
    student_id: str,
    course_id: str
) -> str:
    """Check whether all prerequisites are completed."""

    student = get_student_record(student_id)
    course = get_course_record(course_id)

    if not student or not course:
        return json.dumps({
            "error": "Student or course not found"
        })

    completed = student["completed_courses"]
    required = course["prerequisites"]

    missing = [
        c for c in required
        if c not in completed
    ]

    return json.dumps({
        "passed": len(missing) == 0,
        "missing_courses": missing
    })


@mcp.resource("university://policies/registration")
def registration_policy() -> str:
    """Registration policy resource."""

    return json.dumps(get_registration_policy())


@mcp.prompt()
def analyze_registration(
    student_id: str,
    course_id: str
) -> str:

    return (
        f"Analyze registration for {student_id} "
        f"and course {course_id}. Check prerequisites, "
        "registration holds, availability and policies."
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
