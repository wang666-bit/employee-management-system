package com.employee.controller;

import com.employee.entity.User;
import com.employee.service.IUserService;
import com.employee.utils.Result;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.web.bind.annotation.*;
import javax.annotation.Resource;

@Api(tags = "用户模块")
@RestController
@RequestMapping("/user")
public class UserController {

    @Resource
    private IUserService userService;

    @ApiOperation("用户登录")
    @PostMapping("/login")
    public Result<String> login(@RequestParam String username, @RequestParam String password) {
        try {
            return Result.success(userService.login(username, password));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @ApiOperation("用户注册")
    @PostMapping("/register")
    public Result<Boolean> register(@RequestBody User user) {
        try {
            return Result.success(userService.register(user));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }
}