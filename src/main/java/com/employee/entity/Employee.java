package com.employee.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.math.BigDecimal;
import java.io.Serializable;

@Data
@TableName("employee")
public class Employee implements Serializable {
    @TableId(value = "id", type = IdType.AUTO)
    private Long id;
    private String username;
    private String name;
    private BigDecimal salary;
    private String photo;
}