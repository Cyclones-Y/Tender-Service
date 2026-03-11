import os
from typing import Any, TypeVar

from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)

class DeepSeekModel:
    """
    DeepSeek 模型
    """

    @classmethod
    def create_model(cls) -> ChatDeepSeek:
        api_key = os.getenv("DEEPSEEK_API_KEY")
        base_url = os.getenv("DEEPSEEK_BASE_URL")
        if not api_key:
            raise RuntimeError("缺少环境变量 DEEPSEEK_API_KEY")
        return ChatDeepSeek(model="deepseek-chat", api_key=api_key, base_url=base_url)

    @classmethod
    def build_structured_agent(cls, response_format: type[T]) -> Any:
        model = cls.create_model()
        agent = create_agent(model=model, response_format=response_format)
        return agent
