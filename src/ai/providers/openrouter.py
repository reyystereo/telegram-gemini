from openai import OpenAI

from src.ai.providers.base import AIProvider
from src.config.settings import settings


class OpenRouterProvider(AIProvider):

    def __init__(self):

        self.client = OpenAI(
            api_key=settings.openrouter_api_key,
            base_url="https://openrouter.ai/api/v1",
        )

        self.model = settings.model

    def generate(self, prompt: str) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.choices[0].message.content
