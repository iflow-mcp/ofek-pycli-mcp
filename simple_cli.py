#!/usr/bin/env python
"""Simple CLI for testing MCP server"""
import click

@click.command()
@click.option("--name", "-n", default="World", help="Name to greet")
def greet(name: str) -> None:
    """Greet someone by name"""
    click.echo(f"Hello, {name}!")

if __name__ == "__main__":
    greet()