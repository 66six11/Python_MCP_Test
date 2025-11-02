"""
Test script for the API client
"""

import asyncio
from api_client import APIClient, SyncAPIClient


async def test_async_client():
    """Test the async API client"""
    print("Testing async client...")
    client = APIClient()
    
    try:
        # Test string data
        string_data = await client.get_string_data()
        print(f"String data: {string_data}")
        
        # Test number data
        number_data = await client.get_number_data()
        print(f"Number data: {number_data}")
        
        # Test boolean data
        boolean_data = await client.get_boolean_data()
        print(f"Boolean data: {boolean_data}")
        
        # Test object data
        object_data = await client.get_object_data()
        print(f"Object data: {object_data}")
        
        # Test array data
        array_data = await client.get_array_data()
        print(f"Array data: {array_data}")
        
        # Test complex data
        complex_data = await client.get_complex_data()
        print(f"Complex data: {complex_data}")
        
        # Test all data
        all_data = await client.get_all_data_types()
        print(f"All data types retrieved successfully")
        
    except Exception as e:
        print(f"Error testing async client: {e}")
    finally:
        await client.close()


def test_sync_client():
    """Test the sync API client"""
    print("\nTesting sync client...")
    client = SyncAPIClient()
    
    try:
        # Test string data
        string_data = client.get_string_data()
        print(f"String data: {string_data}")
        
        # Test number data
        number_data = client.get_number_data()
        print(f"Number data: {number_data}")
        
        # Test boolean data
        boolean_data = client.get_boolean_data()
        print(f"Boolean data: {boolean_data}")
        
        # Test object data
        object_data = client.get_object_data()
        print(f"Object data: {object_data}")
        
        # Test array data
        array_data = client.get_array_data()
        print(f"Array data: {array_data}")
        
        # Test complex data
        complex_data = client.get_complex_data()
        print(f"Complex data: {complex_data}")
        
        # Test all data
        all_data = client.get_all_data_types()
        print(f"All data types retrieved successfully")
        
    except Exception as e:
        print(f"Error testing sync client: {e}")
    finally:
        client.close()


if __name__ == "__main__":
    # Test sync client
    test_sync_client()
    
    # Test async client
    asyncio.run(test_async_client())