from datetime import datetime

from src.agent.prompts.history_formatter import format_history
from src.models.conversation import Conversation
from src.models.message import Message
from src.models.role import Role


def test_empty_conversation_returns_empty_string():

    conversation = Conversation()

    assert format_history(conversation) == ""


def test_none_conversation_returns_empty_string():

    assert format_history(None) == ""


def test_history_is_formatted_correctly():

    conversation = Conversation()

    conversation.add_message(
        Message(
            role=Role.USER,
            user_id="1",
            text="Halo",
            platform="telegram",
            timestamp=datetime.now(),
        )
    )

    conversation.add_message(
        Message(
            role=Role.ASSISTANT,
            user_id="1",
            text="Halo juga!",
            platform="telegram",
            timestamp=datetime.now(),
        )
    )

    history = format_history(conversation)

    assert history == (
        "User: Halo\n"
        "Assistant: Halo juga!"
    )


def test_formatter_respects_history_policy():

    conversation = Conversation()

    for i in range(30):

        conversation.add_message(
            Message(
                role=Role.USER,
                user_id="1",
                text=f"Message {i}",
                platform="telegram",
                timestamp=datetime.now(),
            )
        )

    history = format_history(conversation)

    assert "Message 0" not in history

    assert "Message 29" in history
