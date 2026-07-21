from src.ai.provider_factory import ProviderFactory


def run():

    print("\nProvider")

    print("-" * 40)

    try:

        provider = ProviderFactory.create()

        print(
            "Provider Loaded :",
            provider.__class__.__name__
        )

    except Exception as e:

        print("FAILED")

        print(e)
