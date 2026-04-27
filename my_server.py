# my_server.py
from fastmcp import FastMCP

# Create the MCP server instance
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


# --- Run with Streamable HTTP transport ---

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=8000,
        path="/mcp"          # endpoint will be http://localhost:8000/mcp
    )
