import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).resolve().with_name("server.py"))])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            assert [t.name for t in (await session.list_tools()).tools] == ["count_low_stock"]
            result = await session.call_tool("count_low_stock", {"threshold": 2})
            assert not result.isError and result.structuredContent == {"total": 4, "low_stock": 2}
            invalid = await session.call_tool("count_low_stock", {"threshold": -1})
            assert invalid.isError
    print("MCP discovery, inclusive count, and input rejection passed")


asyncio.run(main())
