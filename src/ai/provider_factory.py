from src.config.settings import settings

from src.ai.provider_registry import PROVIDERS


class ProviderFactory:

    @staticmethod
    def create():

        provider_name = settings.ai_provider.lower()

        provider_class = PROVIDERS.get(provider_name)

        if provider_class is None:
            raise ValueError(
                f"Provider '{provider_name}' belum tersedia."
            )

        return provider_class()
