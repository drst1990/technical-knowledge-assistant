class FakeLLM:
    def __init__(self):
        self.last_prompt = ""


    def generate_response(self, prompt: str) -> str:
        self.last_prompt = prompt
        return "Das ist eine simulierte Antwort."