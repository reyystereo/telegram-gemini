from src.services.memory_service import MemoryService
from src.conversation.message_factory import create_user_message


def test_get_returns_conversation():

    memory = MemoryService()

    conversation = memory.get("user-1")

    assert conversation is not None


def test_same_user_returns_same_conversation():

    memory = MemoryService()

    first = memory.get("user")

    second = memory.get("user")

    assert first is second


def test_clear_memory():

    memory = MemoryService()

    conversation = memory.get("user")

    conversation.add_message(
        create_user_message(
            user_id="user",
            text="Halo",
            platform="telegram",
        )
    )

    assert not conversation.is_empty()

    memory.clear("user")

    assert conversation.is_empty()
