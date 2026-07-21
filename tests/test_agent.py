from src.agent.agent import Agent
from src.models.response import Response
from src.services.memory_service import MemoryService


class FakeAIService:

    def ask(self, prompt: str) -> Response:

        return Response(
            text="Halo dari Fake AI"
        )


def test_agent_adds_messages_and_returns_response():

    memory = MemoryService()

    agent = Agent(
        ai_service=FakeAIService(),
        memory_service=memory,
    )

    response = agent.ask(
        message="Halo",
        user_id="user-1",
        platform="telegram",
    )

    conversation = memory.get("user-1")

    assert isinstance(response, Response)

    assert response.text == "Halo dari Fake AI"

    assert len(conversation.messages) == 2

    assert conversation.messages[0].role.value == "user"

    assert conversation.messages[0].text == "Halo"

    assert conversation.messages[1].role.value == "assistant"

    assert conversation.messages[1].text == "Halo dari Fake AI"
