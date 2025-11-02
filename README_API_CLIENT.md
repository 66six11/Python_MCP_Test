# MCP Test API Client

This MCP server connects to the MCP Test API and exposes its functionality through MCP tools and resources based on the API documentation.

## Features

- Tools for retrieving all data types from the MCP Test API
- Resource access patterns for retrieving specific data types
- Progress reporting for long-running operations
- Structured responses with error handling
- No authentication required

## API Endpoints

The server provides access to the following API endpoints:

1. `GET /api/data/string` - Returns a simple string
2. `GET /api/data/number` - Returns a number
3. `GET /api/data/boolean` - Returns a boolean value
4. `GET /api/data/object` - Returns an object with multiple properties
5. `GET /api/data/array` - Returns an array of strings
6. `GET /api/data/complex` - Returns a complex nested object

## Configuration

By default, the server connects to `http://localhost:5235`. To change this:

```bash
export API_BASE_URL="http://your-api-host:port"
```

## Installation

Make sure you have uv installed:
```bash
pip install uv
```

Install dependencies:
```bash
uv add "mcp[cli]"
```

## Running the Server

### Development Mode with Test Environment
```bash
python start_test_environment.py
```

This will start both the test API server (on port 5235) and the MCP server (on port 6277).

### Development Mode (MCP Server Only)
```bash
uv run mcp dev server.py
```

Note: This requires a separate API server running on `http://localhost:5235`.

### Install in Claude Desktop
```bash
uv run mcp install server.py
```

### Run Directly
```bash
python server.py
```

## Available Tools

1. `get_string_data` - Get string data from the API
2. `get_number_data` - Get number data from the API
3. `get_boolean_data` - Get boolean data from the API
4. `get_object_data` - Get object data from the API
5. `get_array_data` - Get array data from the API
6. `get_complex_data` - Get complex data from the API
7. `list_all_data_types` - List all available data types
8. `get_all_data` - Get all data types in a single call
9. `fetch_data_with_progress` - Fetch data with progress reporting

## Available Resources

- `api://data/{data_type}` - Get specific data type (string, number, boolean, object, array, complex)

## Example Usage

Once the server is running, you can use any of the tools in an MCP-enabled client like Claude Desktop.