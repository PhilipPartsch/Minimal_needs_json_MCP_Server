# from:
# https://scrapfly.io/blog/posts/how-to-build-an-mcp-server-in-python-a-complete-guide
# for:
# https://code.visualstudio.com/docs/copilot/customization/mcp-servers

from mcp.server.fastmcp import FastMCP

# create Server
mcp = FastMCP("sayHello")

# minimum tool
@mcp.tool()
def sayHello(name: str) -> str:
    """Say Hello to a person."""
    return f"Hello, {name}!"


# run Server (stdio for Continue / VS Code)
if __name__ == "__main__":
    mcp.run(transport="stdio")
