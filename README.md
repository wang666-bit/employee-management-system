# 基于 SpringBoot 的员工管理系统

## 一、项目概述

本项目是一个基于 **Spring Boot 2.7.15** + **MyBatis-Plus** 的员工管理系统后端服务，提供员工信息管理、用户认证、薪资统计等功能。前后端分离架构，通过 RESTful API 与前端交互。

## 二、技术栈

| 技术                 | 版本      | 说明                  |
| -------------------- | --------- | --------------------- |
| Spring Boot          | 2.7.15    | 基础框架              |
| MyBatis-Plus         | 3.5.3.1   | ORM 框架，简化 CRUD   |
| MySQL                | 8.0       | 关系型数据库          |
| Sa-Token             | 1.37.0    | 轻量级权限认证框架    |
| Knife4j (Swagger)    | 3.0.3     | API 接口文档自动生成  |
| Lombok               | -         | 简化实体类代码        |
| EasyExcel            | 3.3.2     | Excel 导入导出        |
| Hutool               | 5.8.25    | Java 工具类库         |
| C3P0                 | 0.9.5.5   | 数据库连接池          |
| Commons FileUpload   | 1.4       | 文件上传组件          |
| JDK                  | 1.8       | Java 运行环境         |
| Maven                | -         | 项目管理与构建        |

## 三、项目结构

```
src/main/java/com/employee/
├── EmployeeApplication.java        # 启动类
├── config/
│   ├── CorsConfig.java             # 跨域配置
│   ├── GlobalExceptionHandler.java # 全局异常处理
│   ├── Knife4jConfig.java          # Knife4j 接口文档配置
│   ├── MyBatisPlusConfig.java      # MyBatis-Plus 分页插件配置
│   └── SaTokenConfig.java          # Sa-Token 鉴权拦截 & 静态资源配置
├── controller/
│   ├── EmployeeController.java     # 员工管理接口
│   └── UserController.java         # 用户认证接口
├── entity/
│   ├── Employee.java               # 员工实体
│   └── User.java                   # 用户实体
├── mapper/
│   ├── EmployeeMapper.java         # 员工 Mapper
│   └── UserMapper.java             # 用户 Mapper
├── service/
│   ├── IEmployeeService.java       # 员工服务接口
│   ├── IUserService.java           # 用户服务接口
│   └── impl/
│       ├── EmployeeServiceImpl.java # 员工服务实现
│       └── UserServiceImpl.java     # 用户服务实现
└── utils/
    └── Result.java                 # 统一响应结果封装
```

## 四、数据库设计

### 4.1 用户表 (user)

| 字段名    | 类型         | 说明     |
| --------- | ------------ | -------- |
| id        | BIGINT (PK)  | 主键自增 |
| username  | VARCHAR      | 用户名   |
| password  | VARCHAR      | 密码(MD5)|

### 4.2 员工表 (employee)

| 字段名    | 类型         | 说明          |
| --------- | ------------ | ------------- |
| id        | BIGINT (PK)  | 主键自增      |
| username  | VARCHAR      | 用户名(唯一)  |
| name      | VARCHAR      | 姓名          |
| salary    | DECIMAL      | 薪资          |
| photo     | VARCHAR      | 照片文件名    |

### 4.3 建库建表 SQL

```sql
CREATE DATABASE IF NOT EXISTS employee_db DEFAULT CHARACTER SET utf8mb4;

USE employee_db;

CREATE TABLE IF NOT EXISTS user (
    id       BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50)  NOT NULL,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS employee (
    id       BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50)   NOT NULL,
    name     VARCHAR(50)   NOT NULL,
    salary   DECIMAL(10,2) NOT NULL,
    photo    VARCHAR(255)
);
```

## 五、功能模块

### 5.1 用户认证模块 (`/user`)

| 接口        | 方法   | 路径              | 说明                              |
| ----------- | ------ | ----------------- | --------------------------------- |
| 用户注册    | POST   | `/user/register`  | 注册新用户，密码经 MD5 加密存储   |
| 用户登录    | POST   | `/user/login`     | 验证用户名密码，返回 Sa-Token 令牌|

**注册请求示例：**
```json
POST /user/register
{
    "username": "zhangsan",
    "password": "123456"
}
```

**登录请求示例（form 表单方式）：**
```
POST /user/login?username=zhangsan&password=123456

响应：
{
    "code": 200,
    "msg": "操作成功",
    "data": "token-value-xxxxx"
}
```

> 登录成功后，后续请求需在 Header 中携带 `token: token-value-xxxxx`

### 5.2 员工管理模块 (`/employee`)

| 接口           | 方法     | 路径                 | 说明                         |
| -------------- | -------- | -------------------- | ---------------------------- |
| 分页查询       | GET      | `/employee/page`     | 分页 + 姓名/用户名模糊搜索   |
| 新增员工       | POST     | `/employee/add`      | 新增员工信息                 |
| 修改员工       | PUT      | `/employee/update`   | 根据ID修改员工信息           |
| 删除员工       | DELETE   | `/employee/delete/{id}`| 根据ID删除员工              |
| 查询员工       | GET      | `/employee/get/{id}` | 根据ID查询员工详情           |
| 上传照片       | POST     | `/employee/upload`   | 上传员工照片                 |
| 工资统计       | GET      | `/employee/statics`  | 总人数/总薪资/平均/最高/最低 |
| 薪资区间统计   | GET      | `/employee/salaryRange`| 按薪资区间统计人数分布     |

#### 分页查询参数

```
GET /employee/page?pageNum=1&pageSize=10&name=张&username=zs
```

| 参数     | 类型   | 必填 | 说明                |
| -------- | ------ | ---- | ------------------- |
| pageNum  | int    | 否   | 页码，默认 1        |
| pageSize | int    | 否   | 每页条数，默认 10   |
| name     | String | 否   | 姓名模糊查询        |
| username | String | 否   | 用户名模糊查询      |

#### 新增员工请求示例

```json
POST /employee/add
{
    "username": "zs",
    "name": "张三",
    "salary": 8000.00
}
```

#### 工资统计响应示例

```json
GET /employee/statics

{
    "code": 200,
    "msg": "操作成功",
    "data": {
        "totalUser": 50,
        "totalSalary": 350000.00,
        "avgSalary": 7000.00,
        "maxSalary": 15000.00,
        "minSalary": 3000.00
    }
}
```

#### 薪资区间统计响应示例

```json
GET /employee/salaryRange

{
    "code": 200,
    "msg": "操作成功",
    "data": {
        "0-3k": 5,
        "3k-6k": 20,
        "6k-10k": 18,
        "10k+": 7
    }
}
```

## 六、统一响应格式

所有接口返回统一格式 `Result<T>`：

```json
{
    "code": 200,        // 200=成功, 500=失败
    "msg": "操作成功",   // 提示信息
    "data": {}          // 返回数据
}
```

## 七、认证与鉴权

- 使用 **Sa-Token** 实现登录认证与接口鉴权
- Token 有效期：**30 天**（`timeout: 2592000` 秒）
- 除登录、注册、接口文档外，所有接口均需携带 token
- 未登录访问受保护接口将返回：`{"code": 500, "msg": "未登录，请先登录！"}`
- 静态资源 `/photos/**` 可直接访问，用于展示员工照片

### 免鉴权路径（白名单）

```
/user/login
/user/register
/doc.html
/webjars/**
/swagger-resources
/v2/api-docs
/photos/**
```

## 八、接口文档（Knife4j）

启动项目后访问：**http://localhost:8989/doc.html**

在 Swagger/Knife4j 页面中，需要先调用 `/user/login` 获取 token，然后点击页面右上角的 **Authorize** 按钮，填入 token 值进行全局认证。

## 九、快速开始

### 9.1 环境要求

- JDK 1.8+
- Maven 3.6+
- MySQL 8.0+

### 9.2 数据库配置

1. 创建数据库 `employee_db`
2. 执行上述[建库建表 SQL](#43-建库建表-sql)
3. 修改 `application.yml` 中的数据库连接信息（用户名、密码）

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/employee_db?useUnicode=true&characterEncoding=utf-8&useSSL=false&serverTimezone=Asia/Shanghai
    username: root
    password: 123456
```

### 9.3 启动项目

```bash
# 方式一：Maven 命令启动
mvn spring-boot:run

# 方式二：打包后启动
mvn clean package -DskipTests
java -jar target/employee-0.0.1-SNAPSHOT.jar
```

### 9.4 验证

- 服务端口：**8989**
- 接口文档：http://localhost:8989/doc.html
- 健康检查：http://localhost:8989/employee/statics

## 十、核心配置说明

### 10.1 跨域配置 (CorsConfig.java)

支持所有来源的跨域请求，允许 `GET/POST/PUT/DELETE` 方法，允许携带 Cookie。

### 10.2 全局异常处理 (GlobalExceptionHandler.java)

- 捕获 Sa-Token `NotLoginException`，返回未登录提示
- 捕获其他 `Exception`，返回统一错误格式

### 10.3 文件上传

- 支持最大文件：**10MB**
- 上传目录：项目根目录下的 `photos/` 文件夹
- 文件命名：`时间戳 + 原文件后缀`，防止重名冲突

### 10.4 MyBatis-Plus 配置

- 开启驼峰命名自动映射 (`map-underscore-to-camel-case`)
- 开启 SQL 日志输出（开发调试用）
- 主键策略：数据库自增 (`id-type: auto`)
- 分页插件：MySQL 方言

## 十一、可扩展方向

- [ ] 集成 EasyExcel 实现员工数据批量导入导出
- [ ] 添加角色权限管理（管理员/普通用户）
- [ ] 员工部门管理
- [ ] 操作日志记录
- [ ] 数据校验增强（使用 `@Valid` + JSR303）
- [ ] 前端页面开发（Vue/React）
