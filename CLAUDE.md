# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is an AstrBot plugin development workspace. It contains the AstrBot source (read-only reference), plugin development docs, and a `MyPlugin/` working directory for custom plugins.

## Project Structure

```
AstrBot-Plug-in/
├── AstrBot/                # AstrBot source — DO NOT MODIFY
├── 插件开发文档/            # Doc pointers — DO NOT MODIFY
├── 插件开发模板/            # Templates — DO NOT MODIFY
└── MyPlugin/               # Your plugin workspace
    ├── 开发中/              # Plugins under development
    └── 已完成/              # Finished, in-use plugins
```

**Rule:** Never modify files inside `AstrBot/`, `插件开发文档/`, or `插件开发模板/`.

## Plugin Architecture

AstrBot calls plugins "Stars". A plugin is a Python class inheriting from `Star` (defined in `astrbot.api.star`). Plugins live in `main.py` and are loaded at runtime via injection.

### Minimal Plugin Structure

```
my_plugin/
├── main.py              # Plugin entry point (must be named main.py)
├── metadata.yaml        # Plugin metadata (name, version, author, desc)
├── requirements.txt     # Third-party dependencies (optional)
├── _conf_schema.json    # Config schema for WebUI editor (optional)
└── logo.png             # Plugin icon, 256x256 (optional)
```

### Core API Imports

```python
from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.star import Context, Star
from astrbot.api import logger
import astrbot.api.message_components as Comp
```

### Key Concepts

- **`Star` base class**: All plugins extend `Star`. The `__init__` receives a `Context` object that provides access to all AstrBot subsystems.
- **`AstrMessageEvent`**: The event object passed to every handler. Use it to get sender info, message content, and to send replies.
- **`filter` decorators**: Register handlers for commands (`@filter.command`), message types (`@filter.event_message_type`), platform types (`@filter.platform_adapter_type`), permissions (`@filter.permission_type`), and lifecycle hooks (`@filter.on_llm_request`, `@filter.on_decorating_result`, etc.).
- **Message chain**: Messages are lists of components (`Comp.Plain`, `Comp.Image`, `Comp.At`, etc.). Use `event.plain_result()`, `event.image_result()`, or `event.chain_result()` to build replies.
- **`yield` for passive replies**: Handlers use `yield event.plain_result(...)` to send responses. Use `event.send()` inside hooks (non-yield contexts).
- **`event.stop_event()`**: Stops event propagation to subsequent handlers/plugins.
- **`Context` methods**: `context.get_using_provider()` for LLM, `context.send_message()` for proactive messages, `context.get_config()` for configuration, `context.conversation_manager` for dialog history, `context.persona_manager` for personas.

### Command System

- Single command: `@filter.command("name")`
- Command groups: `@filter.command_group("group")` then `@group.command("sub")`
- Parameters auto-parsed from function signature: `async def cmd(self, event, a: int, b: str)`
- Aliases: `@filter.command("cmd", alias={"别名1", "别名2"})`

### Configuration Schema (`_conf_schema.json`)

Types: `string`, `text` (textarea), `int`, `float`, `bool`, `object` (nested via `items`), `list`. Special keys: `description`, `hint`, `obvious_hint`, `default`, `options` (dropdown), `editor_mode`, `invisible`.

Config is injected as `AstrBotConfig` (a dict subclass) in `__init__(self, context, config)`.

### LLM Tool Registration

```python
from astrbot.api import FunctionTool
# In __init__:
self.context.add_llm_tools(MyTool())
```

Or decorator-based: `@filter.llm_tool(name="tool_name")`.

## Development Commands

### Running AstrBot (for plugin testing)

```bash
cd AstrBot
uv sync                         # Install dependencies (~6-7 min)
uv run main.py                  # Start AstrBot, WebUI at http://localhost:6185
```

### Linting

```bash
cd AstrBot
uv run ruff check .             # Static analysis
uv run ruff format .            # Auto-format
```

### PR Validation

```bash
cd AstrBot
make pr-test-neo                # Quick CI-like check
make pr-test-full               # Full validation
```

### Plugin Development Workflow

1. Place plugin in `MyPlugin/开发中/<plugin_name>/`
2. Copy/symlink into `AstrBot/data/plugins/` for testing
3. Start AstrBot: `uv run main.py`
4. Reload plugin from WebUI (插件管理 → 重载插件)
5. Move to `MyPlugin/已完成/` when done

## Coding Conventions for Plugins

- Use `from astrbot.api import logger`, never `import logging`
- Use async HTTP libraries (`aiohttp`, `httpx`), never `requests`
- Store persistent data in `data/` directory, not in plugin directory
- All handler functions must be defined inside the plugin class
- Handler docstrings are parsed and shown to users — always write them
- Use `ruff format` before committing
