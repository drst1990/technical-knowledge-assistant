import os

from assistant.fake_llm import FakeLLM
from assistant.llm import LLMClient


def create_llm():
    provider = os.getenv("LLM_PROVIDER", "fake").lower()

    if provider == "fake":
        return FakeLLM()

    if provider == "openai":
        return LLMClient()

    raise ValueError(f"Unsupported LLM provider: {provider}")
