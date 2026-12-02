"""Exercise a real MCP stdio session without a language model."""

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pydantic import AnyUrl


async def check(job_id: str) -> None:
    config = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("mcp_server.py").resolve())],
    )
    async with stdio_client(config) as (reader, writer):
        async with ClientSession(reader, writer) as client:
            session = await client.initialize()
            tools = await client.list_tools()
            assert {tool.name for tool in tools.tools} == {"media_job_overview", "media_job_rows"}
            docs = await client.read_resource(AnyUrl("aive://book/guide"))
            assert "source seconds" in docs.contents[0].text
            prompts = await client.list_prompts()
            assert [prompt.name for prompt in prompts.prompts] == ["review_opening"]
            prompt = await client.get_prompt("review_opening", {"job_id": job_id})
            assert job_id in prompt.messages[0].content.text
            overview = await client.call_tool("media_job_overview", {"job_id": job_id})
            assert not overview.isError, overview.content
            assert overview.structuredContent["job_id"] == job_id
            scenes = await client.call_tool(
                "media_job_rows", {"job_id": job_id, "artifact": "scenes", "limit": 1}
            )
            assert not scenes.isError, scenes.content
            assert len(scenes.structuredContent["rows"]) == 1
            assert scenes.structuredContent["time_base"] == "source_seconds"
            invalid = await client.call_tool("media_job_overview", {"job_id": ".."})
            assert invalid.isError
            print(f"MCP {session.protocolVersion}: initialization, tools, resource, prompt and job OK")
            print(overview.structuredContent)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python mcp_check.py JOB_ID")
    asyncio.run(asyncio.wait_for(check(sys.argv[1]), timeout=20))
