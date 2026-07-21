from src.ai.provider_factory import ProviderFactory
from src.models.response import Response


class AIService:

    def __init__(self):

        self.provider = ProviderFactory.create()

    def ask(self, prompt: str) -> Response:

        try:

            answer = self.provider.generate(prompt)

            return Response(
                text=answer
            )

        except Exception as error:

            print(f"[AI ERROR] {error}")

            return Response(
                text=(
                    "⚠️ AI sedang mengalami gangguan.\n\n"
                    "Silakan coba beberapa saat lagi."
                ),
                finish_reason="error",
                metadata={
                    "exception": str(error)
                },
            )
