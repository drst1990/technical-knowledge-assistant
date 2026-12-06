from assistant.fake_llm import FakeLLM


def test_client_initialization():
    llm = FakeLLM()

    assert llm is not None

def test_generate_response():
    llm = FakeLLM()

    answer = llm.generate_response("Antworte mit genau einem Satz: Was ist Python?")

    assert isinstance(answer, str)
    assert answer == "Das ist eine simulierte Antwort."