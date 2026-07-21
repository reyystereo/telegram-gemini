from src.config.settings import settings


def run():

    print("\nEnvironment")

    print("-" * 40)

    print(
        "AI Provider :",
        settings.ai_provider
    )

    print(
        "Model       :",
        settings.model
    )

    print(
        "Gemini Key  :",
        "OK" if settings.gemini_api_key else "NOT FOUND"
    )

    print(
        "Telegram    :",
        "OK" if settings.telegram_token else "NOT FOUND"
    )

    print(
        "Debug       :",
        settings.debug
    )
