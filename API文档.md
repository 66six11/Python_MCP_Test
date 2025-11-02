# MCP Test API - 接口文档

## 概述

本文档描述了MCP Test API中可用的各种数据接口，每个接口返回不同类型的数据。

## API 列表

### 1. 字符串数据接口

- **接口路径**: `GET /api/data/string`
- **描述**: 返回一个简单的字符串数据
- **请求参数**: 无
- **请求头**: 
  - Accept: application/json
- **成功响应**:
  - 状态码: 200 OK
  - 响应体:
    ```json
    "Hello, this is a string data from API!"
    ```
- **示例响应**:
  ```
  HTTP/1.1 200 OK
  Content-Type: application/json
  
  "Hello, this is a string data from API!"
  ```

### 2. 数字数据接口

- **接口路径**: `GET /api/data/number`
- **描述**: 返回一个数字数据
- **请求参数**: 无
- **请求头**: 
  - Accept: application/json
- **成功响应**:
  - 状态码: 200 OK
  - 响应体:
    ```json
    42
    ```
- **示例响应**:
  ```
  HTTP/1.1 200 OK
  Content-Type: application/json
  
  42
  ```

### 3. 布尔值数据接口

- **接口路径**: `GET /api/data/boolean`
- **描述**: 返回一个布尔值数据
- **请求参数**: 无
- **请求头**: 
  - Accept: application/json
- **成功响应**:
  - 状态码: 200 OK
  - 响应体:
    ```json
    true
    ```
- **示例响应**:
  ```
  HTTP/1.1 200 OK
  Content-Type: application/json
  
  true
  ```

### 4. 对象数据接口

- **接口路径**: `GET /api/data/object`
- **描述**: 返回一个包含多个属性的对象
- **请求参数**: 无
- **请求头**: 
  - Accept: application/json
- **成功响应**:
  - 状态码: 200 OK
  - 响应体:
    ```json
    {
      "id": 1,
      "name": "Sample Object",
      "description": "This is a sample object data",
      "createdAt": "2025-11-02T12:30:45.1234567+08:00"
    }
    ```
- **响应字段说明**:
  - id: 对象唯一标识符 (number)
  - name: 对象名称 (string)
  - description: 对象描述 (string)
  - createdAt: 创建时间 (string, ISO 8601格式)
- **示例响应**:
  ```
  HTTP/1.1 200 OK
  Content-Type: application/json
  
  {
    "id": 1,
    "name": "Sample Object",
    "description": "This is a sample object data",
    "createdAt": "2025-11-02T12:30:45.1234567+08:00"
  }
  ```

### 5. 数组数据接口

- **接口路径**: `GET /api/data/array`
- **描述**: 返回一个字符串数组
- **请求参数**: 无
- **请求头**: 
  - Accept: application/json
- **成功响应**:
  - 状态码: 200 OK
  - 响应体:
    ```json
    [
      "Item 1",
      "Item 2", 
      "Item 3",
      "Item 4",
      "Item 5"
    ]
    ```
- **响应字段说明**:
  - 返回一个包含5个字符串元素的数组
- **示例响应**:
  ```
  HTTP/1.1 200 OK
  Content-Type: application/json
  
  [
    "Item 1",
    "Item 2", 
    "Item 3",
    "Item 4",
    "Item 5"
  ]
  ```

### 6. 复杂对象数据接口

- **接口路径**: `GET /api/data/complex`
- **描述**: 返回一个包含用户信息和产品列表的复杂嵌套对象
- **请求参数**: 无
- **请求头**: 
  - Accept: application/json
- **成功响应**:
  - 状态码: 200 OK
  - 响应体:
    ```json
    {
      "user": {
        "id": 1001,
        "name": "John Doe",
        "email": "john.doe@example.com",
        "isActive": true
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
      "lastUpdated": "2025-11-02T12:30:45.1234567+08:00"
    }
    ```
- **响应字段说明**:
  - user: 用户信息对象
    - id: 用户ID (number)
    - name: 用户名 (string)
    - email: 用户邮箱 (string)
    - isActive: 用户是否激活 (boolean)
  - products: 产品列表数组
    - id: 产品ID (number)
    - name: 产品名称 (string)
    - price: 产品价格 (number)
  - totalProducts: 产品总数 (number)
  - lastUpdated: 最后更新时间 (string, ISO 8601格式)
- **示例响应**:
  ```
  HTTP/1.1 200 OK
  Content-Type: application/json
  
  {
    "user": {
      "id": 1001,
      "name": "John Doe",
      "email": "john.doe@example.com",
      "isActive": true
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
    "lastUpdated": "2025-11-02T12:30:45.1234567+08:00"
  }
  ```

## API 使用示例

### 使用 curl 命令

获取字符串数据:
```bash
curl -X GET "http://localhost:5235/api/data/string" -H "Accept: application/json"
```

获取对象数据:
```bash
curl -X GET "http://localhost:5235/api/data/object" -H "Accept: application/json"
```

### 使用 JavaScript (fetch API)

获取数字数据:
```javascript
fetch('http://localhost:5235/api/data/number')
  .then(response => response.json())
  .then(data => console.log(data));
```

获取数组数据:
```javascript
fetch('http://localhost:5235/api/data/array')
  .then(response => response.json())
  .then(data => console.log(data));
```

## 错误处理

- 200 OK: 请求成功
- 404 Not Found: 请求的接口不存在
- 500 Internal Server Error: 服务器内部错误

## 部署信息

- 本地开发环境: `http://localhost:5235`
- 接口路径前缀: `/api`