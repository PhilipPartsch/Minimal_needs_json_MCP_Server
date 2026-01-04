#from:
#https://scrapfly.io/blog/posts/how-to-build-an-mcp-server-in-python-a-complete-guide

from mcp.server.fastmcp import FastMCP

# Server erstellen
mcp = FastMCP("hello-mcp")

# Einfaches Tool
@mcp.tool()
def hello(name: str) -> str:
    """Say Hello to a person."""
    return f"Hello, {name}!"


# Server starten (stdio für Continue / VS Code)
if __name__ == "__main__":
    mcp.run(transport="stdio")
