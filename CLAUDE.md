# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此仓库中工作时提供指引。

## 仓库概述

这是一个 AstrBot 插件开发工作区。包含 AstrBot 源码（只读参考）、插件开发文档，以及用于自定义插件开发的 `MyPlugin/` 工作目录。

## 项目结构

```
AstrBot-Plug-in/
├── AstrBot/                # AstrBot 源码 — 禁止修改
├── 插件开发文档/            # 文档指针 — 禁止修改
├── 插件开发模板/            # 模板 — 禁止修改
└── MyPlugin/               # 插件工作区
    ├── 开发中/              # 正在开发的插件
    └── 已完成/              # 已完成并正在使用的插件
```

**规则：** 禁止修改 `AstrBot/`、`插件开发文档/`、`插件开发模板/` 三个文件夹中的任何内容。

## 插件架构

AstrBot 将插件称为 "Stars"。插件是继承自 `Star`（定义于 `astrbot.api.star`）的 Python 类。插件主文件必须命名为 `main.py`，在运行时通过注入方式加载。

### 最小插件结构

```
my_plugin/
├── main.py              # 插件入口文件（必须命名为 main.py）
├── metadata.yaml        # 插件元数据（名称、版本、作者、描述）
├── requirements.txt     # 第三方依赖（可选）
├── _conf_schema.json    # WebUI 配置编辑器的 Schema（可选）
└── logo.png             # 插件图标，256x256（可选）
```

### 核心 API 导入

```python
from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.star import Context, Star
from astrbot.api import logger
import astrbot.api.message_components as Comp
```

### 核心概念

- **`Star` 基类**：所有插件继承 `Star`。`__init__` 接收 `Context` 对象，通过它可以访问 AstrBot 所有子系统。
- **`AstrMessageEvent`**：传递给每个处理器的事件对象。用于获取发送者信息、消息内容和发送回复。
- **`filter` 装饰器**：注册各类处理器——指令（`@filter.command`）、消息类型（`@filter.event_message_type`）、平台类型（`@filter.platform_adapter_type`）、权限（`@filter.permission_type`）、生命周期钩子（`@filter.on_llm_request`、`@filter.on_decorating_result` 等）。
- **消息链**：消息由组件列表构成（`Comp.Plain`、`Comp.Image`、`Comp.At` 等）。使用 `event.plain_result()`、`event.image_result()` 或 `event.chain_result()` 构建回复。
- **`yield` 被动回复**：处理器使用 `yield event.plain_result(...)` 发送响应。在钩子函数（非 yield 上下文）中使用 `event.send()`。
- **`event.stop_event()`**：阻止事件继续传播给后续处理器/插件。
- **`Context` 方法**：`context.get_using_provider()` 获取 LLM 提供商、`context.send_message()` 发送主动消息、`context.get_config()` 获取配置、`context.conversation_manager` 管理对话历史、`context.persona_manager` 管理人格设定。

### 指令系统

- 单个指令：`@filter.command("name")`
- 指令组：`@filter.command_group("group")` 然后 `@group.command("sub")`
- 参数从函数签名自动解析：`async def cmd(self, event, a: int, b: str)`
- 指令别名：`@filter.command("cmd", alias={"别名1", "别名2"})`

### 配置 Schema（`_conf_schema.json`）

类型：`string`、`text`（文本域）、`int`、`float`、`bool`、`object`（通过 `items` 嵌套）、`list`。特殊字段：`description`（描述）、`hint`（提示）、`obvious_hint`（醒目提示）、`default`（默认值）、`options`（下拉选项）、`editor_mode`（代码编辑器）、`invisible`（隐藏）。

配置以 `AstrBotConfig`（字典子类）形式在 `__init__(self, context, config)` 中注入。

### LLM 工具注册

```python
from astrbot.api import FunctionTool
# 在 __init__ 中：
self.context.add_llm_tools(MyTool())
```

或使用装饰器方式：`@filter.llm_tool(name="tool_name")`。

## 开发命令

### 运行 AstrBot（用于插件测试）

```bash
cd AstrBot
uv sync                         # 安装依赖（约 6-7 分钟）
uv run main.py                  # 启动 AstrBot，WebUI 地址 http://localhost:6185
```

### 代码检查

```bash
cd AstrBot
uv run ruff check .             # 静态分析
uv run ruff format .            # 自动格式化
```

### PR 验证

```bash
cd AstrBot
make pr-test-neo                # 快速 CI 检查
make pr-test-full               # 完整验证
```

### 插件开发流程

1. 将插件放置在 `MyPlugin/开发中/<插件名>/`
2. 复制/链接到 `AstrBot/data/plugins/` 进行测试
3. 启动 AstrBot：`uv run main.py`
4. 在 WebUI 中重载插件（插件管理 → 重载插件）
5. 开发完成后移至 `MyPlugin/已完成/`

## 插件编码规范

- 使用 `from astrbot.api import logger`，禁止使用 `import logging`
- 使用异步 HTTP 库（`aiohttp`、`httpx`），禁止使用 `requests`
- 持久化数据存储在 `data/` 目录，而非插件自身目录
- 所有处理器函数必须定义在插件类内部
- 处理器的文档字符串会被解析并展示给用户——务必编写
- 提交前使用 `ruff format` 格式化代码
