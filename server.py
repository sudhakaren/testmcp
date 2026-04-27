from fastmcp import FastMCP

# Create the MCP server instance
# Horizon uses `fastmcp inspect server.py:mcp` to discover this object.
# The variable name `mcp` must match what you pass to `fastmcp inspect`.
mcp = FastMCP(
    name="Hello Server",
    instructions="A simple MCP server with a hello tool."
)

# --- Tools ---

@mcp.tool()
def hello(name: str) -> str:
    """
    Greet someone by name.

    Args:
        name: The name of the person to greet.
    Returns:
        A greeting string.
    """
    return f"Hello, {name}! Welcome to FastMCP 🚀"


# --- Local dev only (Horizon ignores this block) ---
if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=8000,
        path="/mcp",          # local: http://localhost:8000/mcp
    )
