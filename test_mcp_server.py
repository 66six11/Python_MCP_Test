"""
Test script for the MCP server
"""

import httpx
import asyncio


async def test_mcp_server():
    """Test the MCP server"""
    # MCP 服务器应该在 http://localhost:8000/mcp 上运行
    base_url = "http://localhost:8000"
    
    async with httpx.AsyncClient() as client:
        try:
            # 尝试获取服务器信息
            response = await client.get(f"{base_url}/mcp")
            print(f"Server response status: {response.status_code}")
            if response.status_code == 200:
                print("MCP server is running!")
                print(f"Response: {response.text}")
            else:
                print(f"Server returned status code: {response.status_code}")
        except Exception as e:
            print(f"Error connecting to MCP server: {e}")
            
        try:
            # 尝试初始化连接
            init_data = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "clientInfo": {
                        "name": "test-client",
                        "version": "1.0.0"
                    }
                }
            }
            
            response = await client.post(
                f"{base_url}/mcp", 
                json=init_data,
                headers={"Content-Type": "application/json"}
            )
            print(f"Initialize response status: {response.status_code}")
            if response.status_code == 200:
                print("MCP server initialized successfully!")
                print(f"Response: {response.text}")
            else:
                print(f"Initialize returned status code: {response.status_code}")
        except Exception as e:
            print(f"Error initializing MCP server: {e}")


if __name__ == "__main__":
    asyncio.run(test_mcp_server())