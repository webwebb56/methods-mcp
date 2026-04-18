#!/usr/bin/env python3
"""methods-mcp HTTP-transport entry point (streamable-http, port 7102)."""
from methods_mcp.server import mcp

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=7102)
