from datetime import datetime

from src.models.conversation import Conversation
from src.models.message import Message
from src.models.role import Role


def test_add_message():

    conversation = Conversation()

    message = Message(
        role=Role.USER,
        user_id="123",
        text="Halo",
        platform="telegram",
        timestamp=datetime.now(),
    )

    conversation.add_message(message)

    assert len(conversation.messages) == 1

    assert conversation.messages[0] == message


def test_clear_conversation():

    conversation = Conversation()

    message = Message(
        role=Role.USER,
        user_id="123",
        text="Halo",
        platform="telegram",
        timestamp=datetime.now(),
    )

    conversation.add_message(message)

    conversation.clear()

    assert len(conversation.messages) == 0


def test_last_message():

    conversation = Conversation()

    assert conversation.last_message() is None

    message = Message(
        role=Role.USER,
        user_id="123",
        text="Halo",
        platform="telegram",
        timestamp=datetime.now(),
    )

    conversation.add_message(message)

    assert conversation.last_message() == message


def test_is_empty():

    conversation = Conversation()

    assert conversation.is_empty() is True

    conversation.add_message(
        Message(
            role=Role.USER,
            user_id="1",
            text="Halo",
            platform="telegram",
            timestamp=datetime.now(),
        )
    )

    assert conversation.is_empty() is False


def test_message_count():

    conversation = Conversation()

    for i in range(5):

        conversation.add_message(
            Message(
                role=Role.USER,
                user_id="1",
                text=str(i),
                platform="telegram",
                timestamp=datetime.now(),
            )
        )

    assert conversation.message_count() == 5


def test_user_and_assistant_count():

    conversation = Conversation()

    for _ in range(3):

        conversation.add_message(
            Message(
                role=Role.USER,
                user_id="1",
                text="Hi",
                platform="telegram",
                timestamp=datetime.now(),
            )
        )

    for _ in range(2):

        conversation.add_message(
            Message(
                role=Role.ASSISTANT,
                user_id="1",
                text="Hello",
                platform="telegram",
                timestamp=datetime.now(),
            )
        )

    assert conversation.user_message_count() == 3

    assert conversation.assistant_message_count() == 2


def test_last_activity():

    conversation = Conversation()

    now = datetime.now()

    conversation.add_message(
        Message(
            role=Role.USER,
            user_id="1",
            text="Halo",
            platform="telegram",
            timestamp=now,
        )
    )

    assert conversation.last_activity() == now


def test_should_summarize():

    conversation = Conversation()

    for i in range(20):

        conversation.add_message(
            Message(
                role=Role.USER,
                user_id="1",
                text=str(i),
                platform="telegram",
                timestamp=datetime.now(),
            )
        )

    assert conversation.should_summarize() is True
