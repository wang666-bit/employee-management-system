package com.employee.service.impl;

import cn.hutool.core.util.StrUtil;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.employee.entity.Employee;
import com.employee.mapper.EmployeeMapper;
import com.employee.service.IEmployeeService;
import com.employee.utils.Result;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class EmployeeServiceImpl extends ServiceImpl<EmployeeMapper, Employee> implements IEmployeeService {

    // ====================== 分页 + 多条件查询 ======================
    @Override
    public Result pageList(Integer pageNum, Integer pageSize, String name, String username) {
        LambdaQueryWrapper<Employee> wrapper = new LambdaQueryWrapper<>();

        // 姓名模糊查询
        if (StrUtil.isNotBlank(name)) {
            String nameTrim = name.trim();
            wrapper.like(Employee::getName, nameTrim);
        }

        // 用户名模糊查询
        if (StrUtil.isNotBlank(username)) {
            String usernameTrim = username.trim();
            wrapper.like(Employee::getUsername, usernameTrim);
        }

        // 按ID降序排序
        wrapper.orderByDesc(Employee::getId);

        // 分页查询
        Page<Employee> page = this.page(new Page<>(pageNum, pageSize), wrapper);
        return Result.success(page);
    }

    // ====================== 新增员工 ======================
    @Override
    public Result add(Employee employee) {
        // 校验必填项
        if (StrUtil.isBlank(employee.getUsername()) ||
                StrUtil.isBlank(employee.getName()) ||
                employee.getSalary() == null) {
            return Result.error("用户名、姓名、薪水不能为空");
        }

        // 检查用户名是否重复
        LambdaQueryWrapper<Employee> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Employee::getUsername, employee.getUsername());
        Employee one = getOne(wrapper);
        if (one != null) {
            return Result.error("该用户名已存在");
        }

        save(employee);
        return Result.success("新增成功");
    }

    // ====================== 修改员工 ======================
    @Override
    public Result update(Employee employee) {
        if (employee.getId() == null) {
            return Result.error("员工ID不能为空");
        }

        updateById(employee);
        return Result.success("修改成功");
    }

    // ====================== 删除员工 ======================
    @Override
    public Result delete(Long id) {
        removeById(id);
        return Result.success("删除成功");
    }

    // ====================== 上传照片 ======================
    @Override
    public Result uploadPhoto(MultipartFile file) {
        // 1. 生成唯一文件名（避免重名）
        String originalName = file.getOriginalFilename();
        String suffix = originalName.substring(originalName.lastIndexOf("."));
        String fileName = System.currentTimeMillis() + suffix;

        // 2. 确保photos文件夹存在
        String projectPath = System.getProperty("user.dir");
        String photoDirPath = projectPath + "/photos/";
        File photoDir = new File(photoDirPath);
        if (!photoDir.exists()) {
            photoDir.mkdirs();
        }

        // 3. 保存文件到本地
        String filePath = photoDirPath + fileName;
        File dest = new File(filePath);
        try {
            file.transferTo(dest);
            return Result.success(fileName);
        } catch (IOException e) {
            e.printStackTrace();
            return Result.error("照片上传失败");
        }
    }

    // ====================== 工资统计 ======================
    @Override
    public Result statics() {
        Map<String, Object> map = new HashMap<>();

        // 总人数
        long totalUser = this.count();

        // 查询所有员工
        List<Employee> list = this.list();
        if (list == null || list.isEmpty()) {
            map.put("totalUser", 0);
            map.put("totalSalary", 0);
            map.put("avgSalary", 0);
            map.put("maxSalary", 0);
            map.put("minSalary", 0);
            return Result.success(map);
        }

        BigDecimal totalSalary = list.stream()
                .map(Employee::getSalary)
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        BigDecimal avgSalary = totalSalary.divide(new BigDecimal(list.size()), 2, RoundingMode.HALF_UP);

        BigDecimal maxSalary = list.stream()
                .map(Employee::getSalary)
                .max(BigDecimal::compareTo)
                .orElse(BigDecimal.ZERO);

        BigDecimal minSalary = list.stream()
                .map(Employee::getSalary)
                .min(BigDecimal::compareTo)
                .orElse(BigDecimal.ZERO);

        map.put("totalUser", totalUser);
        map.put("totalSalary", totalSalary);
        map.put("avgSalary", avgSalary);
        map.put("maxSalary", maxSalary);
        map.put("minSalary", minSalary);

        return Result.success(map);
    }

    // ====================== 按照区间统计人数图形 ======================
    @Override
    public Result salaryRange() {
        List<Employee> list = this.list();
        Map<String, Integer> map = new HashMap<>();

        int a = 0; // 0-3000
        int b = 0; // 3000-6000
        int c = 0; // 6000-10000
        int d = 0; // 10000+

        for (Employee emp : list) {
            BigDecimal salary = emp.getSalary();
            if (salary == null) continue;

            if (salary.compareTo(new BigDecimal("3000")) <= 0) {
                a++;
            } else if (salary.compareTo(new BigDecimal("6000")) <= 0) {
                b++;
            } else if (salary.compareTo(new BigDecimal("10000")) <= 0) {
                c++;
            } else {
                d++;
            }
        }

        map.put("0-3k", a);
        map.put("3k-6k", b);
        map.put("6k-10k", c);
        map.put("10k+", d);

        return Result.success(map);
    }
}