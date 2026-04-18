import random

from fastmcp import FastMCP


mcp = FastMCP(name = 'My Server')

@mcp.tool
def roll_dice(sides: int = 6) -> int:
    """Roll a dice with the given number of sides."""
    return random.randint(1, sides)

@mcp.tool
def greet(name: str) -> str:
    """Greet the given name."""
    return f"Hello, {name}!"

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool
def calculate_area(radius: float) -> float:
    """Calculate the area of a circle given its radius."""
    import math
    return math.pi * radius ** 2

# Resource : Server Information
@mcp.resource("info://server")
def server_info():
    """Get server information."""
    return {
        "name": mcp.name,
        "version": mcp.version,
        "description": mcp.description,
    }


if __name__ == "__main__":
    mcp.run(transport='http', host='0.0.0.0', port=8000)