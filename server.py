from typing import Annotated, TypedDict
from pydantic import Field
from mcp.server.fastmcp import FastMCP

server = FastMCP("Inventory Check")
STOCK = (0, 2, 7, 12)


class Counts(TypedDict):
    total: int
    low_stock: int


@server.tool()
def count_low_stock(threshold: Annotated[int, Field(ge=0)]) -> Counts:
    """Count sample entries with stock at or below the given threshold."""
    return {"total": len(STOCK), "low_stock": sum(stock <= threshold for stock in STOCK)}


if __name__ == "__main__":
    server.run(transport="stdio")
