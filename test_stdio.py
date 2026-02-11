#!/usr/bin/env python
"""Test script to run MCP server with stdio transport"""
import subprocess
import sys
import time

# Create a test command
spec = "simple_cli:greet"

# Run the MCP server with stdio transport
cmd = [sys.executable, "-m", "pycli_mcp.cli", spec, "--transport", "stdio"]

print(f"Running: {' '.join(cmd)}")
print("Testing MCP server with stdio transport...")

# Run a simple test by sending initialization request
try:
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # Send initialization request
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

    import json
    proc.stdin.write(json.dumps(init_request) + "\n")
    proc.stdin.flush()

    # Read response
    response = proc.stdout.readline()
    print(f"Response: {response[:200]}...")

    # Send list tools request
    list_tools_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {}
    }

    proc.stdin.write(json.dumps(list_tools_request) + "\n")
    proc.stdin.flush()

    # Read response
    response = proc.stdout.readline()
    print(f"Tools response: {response[:500]}...")

    # Terminate
    proc.terminate()
    proc.wait(timeout=5)

    print("✅ MCP server test completed successfully")

except Exception as e:
    print(f"❌ Test failed: {e}")
    sys.exit(1)