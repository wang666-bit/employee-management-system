# employee-management-system

基于 Spring Boot + MyBatis-Plus + Sa-Token 的员工信息管理与薪资统计系统

## 技术栈

- Spring Boot 2.7.15
- MyBatis-Plus 3.5.3.1
- Sa-Token 1.37.0
- Knife4j 3.0.3
- MySQL 8.0
- C3P0 连接池
- Hutool、Lombok

## 核心功能

- 用户注册与登录（Token认证）
- 员工信息的增删改查（分页/条件查询）
- 员工照片上传与展示
- 工资统计（总人数/总薪资/平均/最大/最小）
- 薪资区间分布统计（0-3K / 3-6K / 6-10K / 10K+）
- 导出员工数据为 Excel 文件

## 接口文档

项目启动后访问：`http://localhost:8989/doc.html`

## 运行方式

1. 创建 MySQL 数据库 `employee_db`
2. 修改 `application.yml` 中的数据库密码
3. 运行 `EmployeeApplication.java`
4. 访问 `http://localhost:8989/doc.html` 测试接口