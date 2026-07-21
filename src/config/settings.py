import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    def __init__(self):

        self.ai_provider = os.getenv(
            "AI_PROVIDER",
            "gemini"
        )

        self.gemini_api_key = os.getenv(
            "GEMINI_API_KEY"
        )

        self.telegram_token = os.getenv(
            "TELEGRAM_BOT_TOKEN"
        )

        self.model = os.getenv(
            "MODEL",
            "gemini-flash-latest"
        )

        self.openrouter_api_key = os.getenv(
            "OPENROUTER_API_KEY"
        )

        self.debug = (
            os.getenv(
                "DEBUG",
                "False"
            ).lower() == "true"
        )


settings = Settings()
