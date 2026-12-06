
import pytest

from assistant.fake_llm import FakeLLM
from assistant.llm import LLMClient
from assistant.llm_factory import create_llm


def test_create_fake_llm(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "fake")

    llm = create_llm()

    assert isinstance(llm, FakeLLM)


def test_create_openai_llm(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")

    llm = create_llm()

    assert isinstance(llm, LLMClient)


def test_invalid_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "unknown")

    with pytest.raises(ValueError):
        create_llm()
