"""
Simple test API server to simulate the MCP Test API
"""

from fastapi import FastAPI
import uvicorn
from datetime import datetime

app = FastAPI(title="MCP Test API", version="1.0.0")


@app.get("/api/data/string")
async def get_string_data():
    """Return a simple string data"""
    return "Hello, this is a string data from API!"


@app.get("/api/data/number")
async def get_number_data():
    """Return a number data"""
    return 42


@app.get("/api/data/boolean")
async def get_boolean_data():
    """Return a boolean data"""
    return True


@app.get("/api/data/object")
async def get_object_data():
    """Return an object with multiple properties"""
    return {
        "id": 1,
        "name": "Sample Object",
        "description": "This is a sample object data",
        "createdAt": datetime.now().isoformat() + "+08:00"
    }


@app.get("/api/data/array")
async def get_array_data():
    """Return an array of strings"""
    return [
        "Item 1",
        "Item 2", 
        "Item 3",
        "Item 4",
        "Item 5"
    ]


@app.get("/api/data/complex")
async def get_complex_data():
    """Return a complex nested object"""
    return {
        "user": {
            "id": 1001,
            "name": "John Doe",
            "email": "john.doe@example.com",
            "isActive": True
        },
        "products": [
            {
                "id": 1,
                "name": "Product A",
                "price": 29.99
            },
            {
                "id": 2,
                "name": "Product B",
                "price": 39.99
            },
            {
                "id": 3,
                "name": "Product C",
                "price": 49.99
            }
        ],
        "totalProducts": 3,
        "lastUpdated": datetime.now().isoformat() + "+08:00"
    }


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=5235)