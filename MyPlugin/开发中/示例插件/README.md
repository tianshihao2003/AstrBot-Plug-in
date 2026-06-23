# 示例插件

这是一个用于演示 AstrBot 插件开发基本结构的示例插件。

## 功能

- `/hello` - 发送问候消息

## 文件说明

- `main.py` - 插件主文件，包含插件类和指令处理逻辑
- `metadata.yaml` - 插件元数据，定义插件名称、版本等信息

## 如何使用

1. 将此文件夹复制到 `AstrBot/data/plugins/` 目录下
2. 在 AstrBot WebUI 的插件管理中重载插件
3. 发送 `/hello` 指令测试

## 开发说明

- 插件类必须继承 `Star` 基类
- 使用 `@filter.command()` 装饰器注册指令
- 使用 `yield event.plain_result()` 发送消息
- 使用 `logger` 记录日志，不要使用 `logging` 模块
