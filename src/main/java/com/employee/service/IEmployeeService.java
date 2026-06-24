package com.employee.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.employee.entity.Employee;
import com.employee.utils.Result;
import org.springframework.web.multipart.MultipartFile;

public interface IEmployeeService extends IService<Employee> {

    // 分页 + 多条件查询
    Result pageList(Integer pageNum, Integer pageSize, String name, String username);

    // 新增员工
    Result add(Employee employee);

    // 修改员工
    Result update(Employee employee);

    // 删除员工
    Result delete(Long id);

    // 上传员工照片
    Result uploadPhoto(MultipartFile file);

    // 工资统计
    Result statics();

    // 按照区间统计人数图形
    Result salaryRange();
}