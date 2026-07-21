from src.agent.context import Context
from src.agent.prompts.prompt_builder import build_prompt

from src.conversation.message_factory import (
    create_ai_message,
    create_user_message,
)

from src.models.response import Response

from src.services.ai_service import AIService
from src.services.memory_service import MemoryService


class Agent:

    def __init__(
        self,
        ai_service: AIService | None = None,
        memory_service: MemoryService | None = None,
    ):

        self.ai = ai_service or AIService()

        self.memory = (
            memory_service
            or MemoryService()
        )

    def ask(
        self,
        message: str,
        user_id: str = "anonymous",
        platform: str = "telegram",
    ) -> Response:

        conversation = self.memory.get(user_id)

        user_message = create_user_message(
            user_id=user_id,
            text=message,
            platform=platform,
        )

        conversation.add_message(user_message)

        context = Context(
            user_id=user_id,
            platform=platform,
            message=message,
        )

        prompt = build_prompt(
            context=context,
            conversation=conversation,
        )

        response = self.ai.ask(prompt)

        ai_message = create_ai_message(
            user_id=user_id,
            text=response.text,
            platform=platform,
        )

        conversation.add_message(ai_message)

        return response
