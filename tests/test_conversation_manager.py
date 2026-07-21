from src.conversation.manager import ConversationManager


def test_same_user_gets_same_conversation():

    manager = ConversationManager()

    c1 = manager.get("123")

    c2 = manager.get("123")

    assert c1 is c2


def test_different_users_have_different_conversations():

    manager = ConversationManager()

    c1 = manager.get("123")

    c2 = manager.get("456")

    assert c1 is not c2


def test_clear_removes_conversation():

    manager = ConversationManager()

    c1 = manager.get("123")

    manager.clear("123")

    c2 = manager.get("123")

    assert c1 is not c2


def test_same_user_returns_same_instance():

    manager = ConversationManager()

    first = manager.get("1")

    second = manager.get("1")

    assert first is second
