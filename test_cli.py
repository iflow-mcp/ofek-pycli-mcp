#!/usr/bin/env python
"""Simple test CLI for testing MCP server"""
import click

@click.command()
@click.option("--name", "-n", default="World", help="Name to greet")
@click.option("--count", "-c", default=1, type=int, help="Number of greetings")
def greet(name: str, count: int) -> None:
    """Simple greeting command for testing MCP server"""
    for _ in range(count):
        click.echo(f"Hello, {name}!")

if __name__ == "__main__":
    greet()