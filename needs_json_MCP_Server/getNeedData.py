from mcp.server.fastmcp import FastMCP

import readNeedsData as rnd

# create Server
mcp = FastMCP("getNeedData")

@mcp.tool()
def getNeedData(need_id: str) -> dict:
    """Get need data from needs.json."""

    needs = rnd.readNeedsData()
    need = rnd.getNeedFromNeeds(needs, need_id)

    return need

# run Server (stdio for Continue / VS Code)
if __name__ == "__main__":
    mcp.run(transport="stdio")
