import asyncio
import os
from dotenv import load_dotenv

from agno.tools.mcp import MCPTools
from agno.agent import Agent
from agno.models.openai import OpenAIChat

load_dotenv()

async def main():
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        raise RuntimeError("OPENAI_API_KEY not found in environment variables")

    # Connect to Weather MCP server
    weather_tools = MCPTools("python weather_mcp_server.py")

    agent = Agent(
        model=OpenAIChat(id="gpt-4o-mini", api_key=openai_key),
        tools=[weather_tools],
        description="AI Agent that gives live weather updates using OpenWeatherMap MCP tool",
        markdown=True,
    )

    # Example query
    await agent.aprint_response("What is the weather in Karachi?")

if __name__ == "__main__":
    asyncio.run(main())
