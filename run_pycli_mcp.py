#!/usr/bin/env python
"""Run pycli-mcp server with a simple CLI"""
import asyncio
import sys

# Add the project to the path
sys.path.insert(0, '/app/auto-mcp-upload/data/7330/src')

from pycli_mcp import CommandMCPServer
from click import command, option

# Create a simple CLI
@command()
@option("--name", "-n", default="World", help="Name to greet")
def greet(name: str) -> None:
    """Greet someone by name"""
    import click
    click.echo(f"Hello, {name}!")

# Create MCP server
server = CommandMCPServer(commands=[greet], stateless=True)

# Run with stdio
async def main():
    from mcp.server.stdio import stdio_server
    from mcp.server.models import InitializationOptions
    from mcp.server import NotificationOptions

    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="pycli_mcp_test",
                server_version="0.1.0",
                capabilities=server.server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())