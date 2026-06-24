package com.employee.controller;

import com.employee.service.IEmployeeService;
import com.employee.utils.Result;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import com.employee.entity.Employee;
import javax.annotation.Resource;

@Api(tags = "员工模块")
@RestController
@RequestMapping("/employee")
public class EmployeeController {

    @Resource
    private IEmployeeService employeeService;

    /**
     * 分页查询
     */
    @GetMapping("/page")
    @ApiOperation("分页查询员工")
    public Result page(
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize,
            String name,
            String username) {
        return employeeService.pageList(pageNum, pageSize, name, username);
    }

    /**
     * 新增员工
     */
    @PostMapping("/add")
    @ApiOperation("新增员工")
    public Result add(@RequestBody Employee employee) {
        return employeeService.add(employee);
    }

    /**
     * 修改员工
     */
    @PutMapping("/update")
    @ApiOperation("修改员工")
    public Result update(@RequestBody Employee employee) {
        return employeeService.update(employee);
    }

    /**
     * 删除员工
     */
    @DeleteMapping("/delete/{id}")
    @ApiOperation("删除员工")
    public Result delete(@PathVariable Long id) {
        return employeeService.delete(id);
    }

    /**
     * 根据ID查询员工
     */
    @GetMapping("/get/{id}")
    @ApiOperation("根据ID查询员工")
    public Result getById(@PathVariable Long id) {
        return Result.success(employeeService.getById(id));
    }

    /**
     * 上传照片
     */
    @PostMapping("/upload")
    @ApiOperation("上传员工照片")
    public Result upload(@RequestParam("file") MultipartFile file) {
        return employeeService.uploadPhoto(file);
    }

    /**
     * 工资统计
     */
    @GetMapping("/statics")
    @ApiOperation("工资统计")
    public Result statics() {
        return employeeService.statics();
    }

    /**
     * 薪资区间统计
     */
    @GetMapping("/salaryRange")
    @ApiOperation("薪资区间统计")
    public Result salaryRange() {
        return employeeService.salaryRange();
    }
}