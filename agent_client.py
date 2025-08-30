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

    mcp_tools = MCPTools("python custom_agent_client.py")

    agent = Agent(
        model=OpenAIChat(id="gpt-4o-mini", api_key=openai_key),
        tools=[mcp_tools],
        description="AI agent that can calculate, search Wikipedia, and use custom maths tool",
        markdown=True,
    )

    await agent.aprint_response("multiply 4 and 6 using MCPTool")

if __name__ == "__main__":
    asyncio.run(main())
