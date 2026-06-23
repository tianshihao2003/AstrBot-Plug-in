from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.star import Context, Star
from astrbot.api import logger


class MyPlugin(Star):
    """示例插件 - 请根据实际需求修改"""

    def __init__(self, context: Context):
        super().__init__(context)

    @filter.command("hello")
    async def hello(self, event: AstrMessageEvent):
        """示例指令：发送问候"""
        user_name = event.get_sender_name()
        logger.info(f"触发 hello 指令，用户: {user_name}")
        yield event.plain_result(f"你好, {user_name}!")

    async def terminate(self):
        """插件卸载/停用时调用"""
        pass
