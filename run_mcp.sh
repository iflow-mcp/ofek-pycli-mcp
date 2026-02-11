#!/bin/bash
# Wrapper script to run pycli-mcp with stdio transport
exec /app/auto-mcp-upload/.venv/bin/python -m pycli_mcp.cli "$@" --transport stdio