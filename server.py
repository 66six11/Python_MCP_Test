"""
Run from the repository root:
    uv run server.py
"""

from mcp.server.fastmcp import FastMCP
from api_client import SyncAPIClient

# Stateful server (maintains session state)
mcp = FastMCP("MCP Test API Server")

# Create API client instance
api_client = SyncAPIClient()


@mcp.tool()
def get_string_data() -> str:
    """Get string data from the API."""
    return api_client.get_string_data()


@mcp.tool()
def get_number_data() -> float:
    """Get number data from the API."""
    return api_client.get_number_data()


@mcp.tool()
def get_boolean_data() -> bool:
    """Get boolean data from the API."""
    return api_client.get_boolean_data()


@mcp.tool()
def get_object_data() -> dict:
    """Get object data from the API."""
    return api_client.get_object_data()


@mcp.tool()
def get_array_data() -> list:
    """Get array data from the API."""
    return api_client.get_array_data()


@mcp.tool()
def get_complex_data() -> dict:
    """Get complex data from the API."""
    return api_client.get_complex_data()


@mcp.tool()
def get_all_data() -> dict:
    """Get all data types from the API."""
    return api_client.get_all_data_types()


@mcp.tool()
def list_all_data_types() -> list:
    """List all available data types."""
    return [
        "string",
        "number",
        "boolean",
        "object",
        "array",
        "complex"
    ]


# Run server with streamable_http transport
if __name__ == "__main__":
    mcp.run(transport="streamable-http")