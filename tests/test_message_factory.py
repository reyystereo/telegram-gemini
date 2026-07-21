from src.conversation.message_factory import (
    create_ai_message,
    create_user_message,
)


def test_create_user_message():

    message = create_user_message(
        user_id="123",
        text="Halo",
        platform="telegram",
    )

    assert message.user_id == "123"
    assert message.text == "Halo"
    assert message.platform == "telegram"


def test_create_ai_message():

    message = create_ai_message(
        user_id="123",
        text="Halo juga",
        platform="telegram",
    )

    assert message.user_id == "123"
    assert message.text == "Halo juga"
