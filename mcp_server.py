#!/usr/bin/env python3
"""methods-mcp stdio entry point.

Cowork / Codex / Claude Desktop config:
    {
      "mcpServers": {
        "methods": {
          "command": "<path>/.venv/bin/python",
          "args": ["<path>/methods-mcp/mcp_server.py"]
        }
      }
    }
"""
from methods_mcp.server import mcp

if __name__ == "__main__":
    mcp.run()
