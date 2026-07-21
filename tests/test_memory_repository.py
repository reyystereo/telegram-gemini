from src.repositories.in_memory_repository import InMemoryRepository


def test_repository_returns_same_conversation():

    repository = InMemoryRepository()

    first = repository.get("user")

    second = repository.get("user")

    assert first is second


def test_repository_clear():

    repository = InMemoryRepository()

    conversation = repository.get("user")

    conversation.clear()

    assert conversation.is_empty()
