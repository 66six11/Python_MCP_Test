import httpx
import os
from typing import Any, Dict, List, Union
from urllib.parse import urljoin


class APIClient:
    def __init__(self, base_url: str = None):
        """
        初始化 API 客户端
        
        Args:
            base_url: API 基础 URL，默认从环境变量 API_BASE_URL 获取，或使用默认值
        """
        self.base_url = base_url or os.getenv("API_BASE_URL", "http://localhost:5235")
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={"Accept": "application/json"}
        )

    async def get_string_data(self) -> str:
        """获取字符串数据"""
        response = await self.client.get("/api/data/string")
        response.raise_for_status()
        return response.json()

    async def get_number_data(self) -> Union[int, float]:
        """获取数字数据"""
        response = await self.client.get("/api/data/number")
        response.raise_for_status()
        return response.json()

    async def get_boolean_data(self) -> bool:
        """获取布尔值数据"""
        response = await self.client.get("/api/data/boolean")
        response.raise_for_status()
        return response.json()

    async def get_object_data(self) -> Dict[str, Any]:
        """获取对象数据"""
        response = await self.client.get("/api/data/object")
        response.raise_for_status()
        return response.json()

    async def get_array_data(self) -> List[str]:
        """获取数组数据"""
        response = await self.client.get("/api/data/array")
        response.raise_for_status()
        return response.json()

    async def get_complex_data(self) -> Dict[str, Any]:
        """获取复杂对象数据"""
        response = await self.client.get("/api/data/complex")
        response.raise_for_status()
        return response.json()

    async def get_all_data_types(self) -> Dict[str, Any]:
        """
        获取所有数据类型的数据
        
        Returns:
            包含所有数据类型的字典
        """
        data = {}
        data["string"] = await self.get_string_data()
        data["number"] = await self.get_number_data()
        data["boolean"] = await self.get_boolean_data()
        data["object"] = await self.get_object_data()
        data["array"] = await self.get_array_data()
        data["complex"] = await self.get_complex_data()
        return data

    async def close(self):
        """关闭客户端连接"""
        await self.client.aclose()


# 同步版本的 API 客户端
class SyncAPIClient:
    def __init__(self, base_url: str = None):
        """
        初始化同步 API 客户端
        
        Args:
            base_url: API 基础 URL，默认从环境变量 API_BASE_URL 获取，或使用默认值
        """
        self.base_url = base_url or os.getenv("API_BASE_URL", "http://localhost:5235")
        self.client = httpx.Client(
            base_url=self.base_url,
            headers={"Accept": "application/json"}
        )

    def get_string_data(self) -> str:
        """获取字符串数据"""
        response = self.client.get("/api/data/string")
        response.raise_for_status()
        return response.json()

    def get_number_data(self) -> Union[int, float]:
        """获取数字数据"""
        response = self.client.get("/api/data/number")
        response.raise_for_status()
        return response.json()

    def get_boolean_data(self) -> bool:
        """获取布尔值数据"""
        response = self.client.get("/api/data/boolean")
        response.raise_for_status()
        return response.json()

    def get_object_data(self) -> Dict[str, Any]:
        """获取对象数据"""
        response = self.client.get("/api/data/object")
        response.raise_for_status()
        return response.json()

    def get_array_data(self) -> List[str]:
        """获取数组数据"""
        response = self.client.get("/api/data/array")
        response.raise_for_status()
        return response.json()

    def get_complex_data(self) -> Dict[str, Any]:
        """获取复杂对象数据"""
        response = self.client.get("/api/data/complex")
        response.raise_for_status()
        return response.json()

    def get_all_data_types(self) -> Dict[str, Any]:
        """
        获取所有数据类型的数据
        
        Returns:
            包含所有数据类型的字典
        """
        data = {}
        data["string"] = self.get_string_data()
        data["number"] = self.get_number_data()
        data["boolean"] = self.get_boolean_data()
        data["object"] = self.get_object_data()
        data["array"] = self.get_array_data()
        data["complex"] = self.get_complex_data()
        return data

    def close(self):
        """关闭客户端连接"""
        self.client.close()


# 使用示例
async def main_async():
    """异步客户端使用示例"""
    client = APIClient()
    try:
        # 获取字符串数据
        string_data = await client.get_string_data()
        print(f"String data: {string_data}")

        # 获取所有数据类型
        all_data = await client.get_all_data_types()
        print(f"All data: {all_data}")
    finally:
        await client.close()


def main_sync():
    """同步客户端使用示例"""
    client = SyncAPIClient()
    try:
        # 获取字符串数据
        string_data = client.get_string_data()
        print(f"String data: {string_data}")

        # 获取所有数据类型
        all_data = client.get_all_data_types()
        print(f"All data: {all_data}")
    finally:
        client.close()


if __name__ == "__main__":
    import asyncio

    # 运行同步示例
    print("Running sync example:")
    main_sync()

    # 运行异步示例
    print("\nRunning async example:")
    asyncio.run(main_async())
