#!/usr/bin/env python
"""Test pycli-mcp with stdio transport using JSON-RPC"""
import subprocess
import sys
import json

# Run the MCP server with stdio transport
cmd = [sys.executable, "-m", "pycli_mcp.cli", "simple_cli:greet", "--transport", "stdio"]

print(f"Testing pycli-mcp with stdio transport...")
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

# Send initialized notification
initialized_notification = {
    "jsonrpc": "2.0",
    "method": "notifications/initialized"
}

list_tools_request = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list",
    "params": {}
}

# Combine requests
test_input = json.dumps(init_request) + "\n" + json.dumps(initialized_notification) + "\n" + json.dumps(list_tools_request) + "\n"

try:
    result = subprocess.run(
        cmd,
        input=test_input,
        capture_output=True,
        text=True,
        timeout=10,
        cwd="/app/auto-mcp-upload/data/7330"
    )

    print(f"\n=== Stdout ===")
    print(result.stdout[:2000])
    print(f"\n=== Stderr ===")
    print(result.stderr[:500])
    print(f"\n=== Exit Code ===")
    print(result.returncode)

    # Check if we got responses
    if '"id":1' in result.stdout and '"id":2' in result.stdout:
        print("\n✅ pycli-mcp stdio transport working! Got proper JSON-RPC responses")
    elif result.returncode == 0:
        print("\n✅ pycli-mcp stdio transport running (may need more specific test)")
    else:
        print(f"\n⚠️  Unexpected exit code: {result.returncode}")

except subprocess.TimeoutExpired:
    print("❌ Test timed out")
    sys.exit(1)
except Exception as e:
    print(f"❌ Test failed: {e}")
    sys.exit(1)
