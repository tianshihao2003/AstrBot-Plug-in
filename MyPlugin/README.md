# MyPlugin - AstrBot 插件开发工作区

本文件夹用于存放和管理自定义的 AstrBot 插件。

## 目录结构

```
MyPlugin/
├── README.md          # 本说明文件
├── 开发中/            # 正在开发和测试的插件
└── 已完成/            # 开发完成并正在使用的插件
```

## 使用说明

### 开发中
将正在开发、调试的插件放在此目录下。插件开发完成后，移动到 `已完成` 目录。

### 已完成
将开发完成、测试通过并正在使用的插件放在此目录下。

## 插件开发参考

- **插件开发文档**: `../AstrBot/docs/zh/dev/star/plugin.md`
- **插件开发新指南**: `../AstrBot/docs/zh/dev/star/plugin-new.md`
- **插件模板参考**: `../AstrBot/astrbot/builtin_stars/`
- **插件发布指南**: `../AstrBot/docs/zh/dev/star/plugin-publish.md`

## 插件目录结构规范

每个插件应包含以下文件：

```
your_plugin/
├── main.py            # 插件主文件（必须）
├── metadata.yaml      # 插件元数据（必须）
├── requirements.txt   # 依赖列表（可选）
├── _conf_schema.json  # 配置模式（可选）
├── logo.png           # 插件图标（可选）
└── skills/            # 技能文件夹（可选）
```

## 注意事项

1. 不要修改 `插件开发模板`、`插件开发文档`、`AstrBot` 三个文件夹中的内容
2. 持久化数据请存储于 `data` 目录下，而非插件自身目录
3. 使用异步库（如 `aiohttp`、`httpx`）进行网络请求，不要使用 `requests`
