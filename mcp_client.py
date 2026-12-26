
import asyncio
import json
import sys

from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def get_registration_data(student_id, course_id):

    server_path = Path(__file__).parent / "mcp_server.py"

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Retrieve student
            student_result = await session.call_tool(
                "get_student",
                {"student_id": student_id}
            )

            # Retrieve course
            course_result = await session.call_tool(
                "get_course",
                {"course_id": course_id}
            )

            # Retrieve policy
            policy_result = await session.call_tool(
                "get_policy",
                {}
            )

            # Check prerequisites
            prerequisite_result = await session.call_tool(
                "check_prerequisites",
                {
                    "student_id": student_id,
                    "course_id": course_id
                }
            )

            # Convert MCP text responses into dictionaries
            def parse_result(result):

                if result.isError:
                    raise RuntimeError(
                        f"MCP tool failed: {result.content}"
                    )

                if not result.content:
                    raise RuntimeError("Empty MCP response")

                return json.loads(result.content[0].text)

            student = parse_result(student_result)
            course = parse_result(course_result)
            policy = parse_result(policy_result)
            prerequisites = parse_result(prerequisite_result)

            return {
                "student": student,
                "course": course,
                "policy": policy,
                "prerequisites": prerequisites
            }


# Independent client test
async def main():

    data = await get_registration_data("S101", "CS401")

    print("\nMCP DATA RECEIVED")

    print("\nStudent:", data["student"])
    print("\nCourse:", data["course"])
    print("\nPolicy:", data["policy"])
    print("\nPrerequisites:", data["prerequisites"])


if __name__ == "__main__":
    asyncio.run(main())
