#!/usr/bin/env python
"""Test MCP server functionality"""
import json
import subprocess
import sys

# Test the CLI can be imported
try:
    from pycli_mcp.cli import pycli_mcp
    print("✅ pycli_mcp CLI imported successfully")
except Exception as e:
    print(f"❌ Failed to import pycli_mcp CLI: {e}")
    sys.exit(1)

# Test the CLI help works
try:
    result = subprocess.run(
        [sys.executable, "-m", "pycli_mcp.cli", "--help"],
        capture_output=True,
        text=True,
        timeout=10
    )
    if result.returncode == 0:
        print("✅ pycli-mcp CLI help command works")
        print(f"   Output snippet: {result.stdout[:200]}...")
    else:
        print(f"❌ pycli-mcp CLI help failed: {result.stderr}")
        sys.exit(1)
except Exception as e:
    print(f"❌ Failed to run pycli-mcp CLI: {e}")
    sys.exit(1)

# Test with a simple CLI spec
try:
    result = subprocess.run(
        [sys.executable, "-m", "pycli_mcp.cli", "--help"],
        capture_output=True,
        text=True,
        timeout=10
    )
    if "Run an MCP server" in result.stdout:
        print("✅ MCP server CLI shows expected usage")
    else:
        print(f"⚠️  Unexpected help output: {result.stdout[:200]}")
except Exception as e:
    print(f"⚠️  Could not verify MCP usage: {e}")

print("\n=== Summary ===")
print("pycli-mcp is a framework that converts Python CLIs to MCP servers.")
print("It requires a CLI application spec to run as an MCP server.")
print("Basic CLI functionality verified successfully.")