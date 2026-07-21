from datetime import datetime

from src.agent.prompts.history_policy import (
    DEFAULT_HISTORY_LIMIT,
    select_messages,
)
from src.models.conversation import Conversation
from src.models.message import Message
from src.models.role import Role


def create_message(index: int) -> Message:
    return Message(
        role=Role.USER,
        user_id="1",
        text=f"Message {index}",
        platform="telegram",
        timestamp=datetime.now(),
    )


def test_none_conversation_returns_empty_list():

    assert select_messages(None) == []


def test_empty_conversation_returns_empty_list():

    conversation = Conversation()

    assert select_messages(conversation) == []


def test_limit_is_applied():

    conversation = Conversation()

    total = DEFAULT_HISTORY_LIMIT + 5

    for i in range(total):
        conversation.add_message(create_message(i))

    messages = select_messages(conversation)

    assert len(messages) == DEFAULT_HISTORY_LIMIT

    assert messages[0].text == f"Message {total - DEFAULT_HISTORY_LIMIT}"

    assert messages[-1].text == f"Message {total - 1}"


def test_when_history_is_smaller_than_limit():

    conversation = Conversation()

    for i in range(5):
        conversation.add_message(
            create_message(i)
        )

    messages = select_messages(conversation)

    assert len(messages) == 5

    assert messages[0].text == "Message 0"

    assert messages[-1].text == "Message 4"


def test_select_messages_uses_conversation():

    conversation = Conversation()

    for i in range(30):

        conversation.add_message(
            create_message(i)
        )

    selected = select_messages(conversation)

    assert len(selected) == 20
