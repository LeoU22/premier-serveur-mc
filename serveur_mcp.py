from mcp.server import MCPServer

# Création du serveur MCP
mcp = MCPServer("Mon premier serveur MCP")


@mcp.tool()
def additionner(a: float, b: float) -> float:
    """Additionne deux nombres."""
    return a + b


@mcp.tool()
def multiplier(a: float, b: float) -> float:
    """Multiplie deux nombres."""
    return a * b


if __name__ == "__main__":
    mcp.run()
