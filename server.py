from fastmcp import FastMCP

# 1. Initialize our FastMCP server instance
# The string name gives identity to the server that the AI client will see
mcp = FastMCP("mcp-server-validator")

# 2. Register our very first basic tool
@mcp.tool()
def ping() -> str:
    """ A simple tool to verify that the MCP server connection is alive and kicking. """
    return "pong"

# 3. Standard entrypoint to fire up the server over the stdio transport layer
if __name__ == "__main__":
    mcp.run()