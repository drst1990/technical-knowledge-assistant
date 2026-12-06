
from types import SimpleNamespace

import pytest

from assistant.llm import LLMClient


class MockResponses:

    def create(self, model, input):
        return SimpleNamespace(
            output_text="Das ist eine Testantwort."
        )


class MockOpenAIClient:

    def __init__(self):
        self.responses = MockResponses()


def test_llm_initialization():
    mock_client = MockOpenAIClient()

    llm = LLMClient(
        model="test-model",
        client=mock_client
    )

    assert llm.client is mock_client
    assert llm.model == "test-model"


def test_generate_response():
    mock_client = MockOpenAIClient()

    llm = LLMClient(client=mock_client)

    answer = llm.generate_response("Was ist Python?")

    assert answer == "Das ist eine Testantwort."

def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    with pytest.raises(ValueError):
        LLMClient(api_key="", client=None)

