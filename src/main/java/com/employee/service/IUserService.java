package com.employee.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.employee.entity.User;

public interface IUserService extends IService<User> {
    boolean register(User user);
    String login(String username, String password);
}
