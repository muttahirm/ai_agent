import asyncio
import os

from dotenv import load_dotenv
from openai import OpenAI

from mcp_client import (
    connect,
    disconnect,
    discover_tools,
    execute_tool,
)

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)


async def main():
    # Step 1: Connect to the MCP Server.
    mcp_client = await connect()
    try:
        # Step 2: Discover all available tools.
        tools = await discover_tools(mcp_client)

        print()
        print("Available Tools")
        print("----------------")

        for tool in tools:
            print(tool.name)
        print()
    finally:
        await disconnect(mcp_client)


if __name__ == "__main__":
    asyncio.run(main())
