#!/usr/bin/env python
"""Test script to verify stdio support"""
import subprocess
import sys
import json

# Create a simple test command file
spec = "simple_cli:greet"

# Run the MCP server with stdio transport
cmd = [sys.executable, "-m", "pycli_mcp.cli", spec, "--transport", "stdio"]

print(f"Testing MCP server with stdio transport...")
print(f"Command: {' '.join(cmd)}")

# Send initialization and list tools requests
init_request = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {
            "name": "test-client",
            "version": "1.0.0"
        }
    }
}

list_tools_request = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list",
    "params": {}
}

# Combine requests
test_input = json.dumps(init_request) + "\n" + json.dumps(list_tools_request) + "\n"

try:
    result = subprocess.run(
        cmd,
        input=test_input,
        capture_output=True,
        text=True,
        timeout=10
    )

    print(f"\n=== Stdout ===")
    print(result.stdout[:1000])
    print(f"\n=== Stderr ===")
    print(result.stderr[:500])
    print(f"\n=== Exit Code ===")
    print(result.returncode)

    if "tools" in result.stdout or result.returncode == 0:
        print("\n✅ MCP server stdio transport working!")
    else:
        print(f"\n⚠️  Unexpected response")

except subprocess.TimeoutExpired:
    print("❌ Test timed out")
    sys.exit(1)
except Exception as e:
    print(f"❌ Test failed: {e}")
    sys.exit(1)