import asyncio, sys
from contextlib import AsyncExitStack
from typing import Optional

from dotenv import load_dotenv
from anthropic import Anthropic

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()  # loads ANTHROPIC_API_KEY from .env if present


class MCPClaudeClient:
    def __init__(self):
        self.exit_stack = AsyncExitStack()
        self.session: Optional[ClientSession] = None
        self.anthropic = Anthropic()

    async def connect(self, server_script_path: str):
        # choose interpreter by extension
        command = "python" if server_script_path.endswith(".py") else "node"
        params = StdioServerParameters(command=command, args=[server_script_path], env=None)

        # open stdio transport and MCP session
        stdio = await self.exit_stack.enter_async_context(stdio_client(params))
        self.stdio_read, self.stdio_write = stdio
        self.session = await self.exit_stack.enter_async_context(ClientSession(self.stdio_read, self.stdio_write))

        # MCP initialize handshake
        await self.session.initialize()

        # show available tools
        tool_list = await self.session.list_tools()
        print("Connected. Tools:", [t.name for t in tool_list.tools])

    async def process(self, query: str) -> str:
        # 1) fetch MCP tools and adapt them to Anthropic’s tools schema
        tool_list = await self.session.list_tools()
        tools_for_claude = [
            {
                "name": t.name,
                "description": t.description or "",
                "input_schema": t.inputSchema,   # already JSON Schema via MCP
            }
            for t in tool_list.tools
        ]

        messages = [{"role": "user", "content": query}]

        # 2) first Claude turn (may produce tool_use blocks)
        resp = self.anthropic.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            tools=tools_for_claude,
            messages=messages,
        )

        # 3) loop: whenever Claude asks to use a tool, call it through MCP
        while True:
            tool_uses = [c for c in resp.content if getattr(c, "type", None) == "tool_use"]
            if not tool_uses:
                # no more tool calls — return final text
                texts = [c.text for c in resp.content if getattr(c, "type", None) == "text"]
                return "\n".join(texts) if texts else "(no text response)"

            # collect results for every requested tool_use
            assistant_content = resp.content  # return the tool_use blocks back to history
            messages.append({"role": "assistant", "content": assistant_content})

            tool_results = []
            for tu in tool_uses:
                result = await self.session.call_tool(tu.name, tu.input or {})
                # hand the result back to Claude, preserving tool_use_id
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tu.id,
                    "content": result.content,  # MCP returns structured content list
                })

            messages.append({"role": "user", "content": tool_results})

            # next Claude turn after tool results
            resp = self.anthropic.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1000,
                tools=tools_for_claude,
                messages=messages,
            )

    async def close(self):
        await self.exit_stack.aclose()


async def main():
    if len(sys.argv) < 2:
        print("Usage: python client.py PATH/TO/server.py")
        sys.exit(1)

    client = MCPClaudeClient()
    try:
        await client.connect(sys.argv[1])
        while True:
            q = input("\nQuery (or 'quit'): ").strip()
            if q.lower() == "quit":
                break
            print(await client.process(q))
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
