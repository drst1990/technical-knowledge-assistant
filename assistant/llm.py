
import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


class LLMClient:

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        client=None,
    ):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-6.2-sol")

        # Client injection enables testing without API requests.
        if client is not None:
            self.client = client
        else:
            api_key = api_key or os.getenv("OPENAI_API_KEY")

            if not api_key:
                raise ValueError(
                    "OPENAI_API_KEY is missing. "
                    "Please configure it in your .env file."
                )

            self.client = OpenAI(api_key=api_key)

    def generate_response(self, prompt: str) -> str:
        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )

        return response.output_text
