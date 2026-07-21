import os

from google import genai
from dotenv import load_dotenv

from .base import AIProvider

load_dotenv()


class GeminiProvider(AIProvider):

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY belum diisi di file .env"
            )

        self.client = genai.Client(api_key=api_key)

        self.model = os.getenv(
            "MODEL",
            "gemini-flash-latest"
        )

    def generate(self, prompt: str) -> str:

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text
