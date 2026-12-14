# GitHub 仓库中文速览

看不懂英文的 GitHub 页面？把仓库链接丢给这个小工具，它用中文告诉你这个项目是干什么的。

## 它能告诉你什么

- 项目简介（作者写的那句介绍）
- 星标数（多少人收藏了它，数字越大越受欢迎）
- 主要编程语言
- 许可证（能不能免费拿来用）
- 最近更新时间（还在不在维护）

## 怎么用

只需要电脑装了 Python，不用安装任何库，不用注册，不用 API Key。

python3 explain.py https://github.com/harry0703/MoneyPrinterTurbo

也可以只写用户名和仓库名：

python3 explain.py harry0703/MoneyPrinterTurbo

## 说明

- 数据来自 GitHub 官方公开接口（api.github.com）
- 没登录调用接口每小时限 60 次，日常够用
- 简介是作者原文，英文项目显示英文原文

## 许可证

MIT，可以自由使用和修改。
