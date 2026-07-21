from datetime import datetime

from src.models.message import Message
from src.models.role import Role


def create_user_message(
    user_id: str,
    text: str,
    platform: str,
) -> Message:
    """
    Membuat message dari user.
    """

    return Message(
        role=Role.USER,
        user_id=user_id,
        text=text,
        platform=platform,
        timestamp=datetime.now(),
    )


def create_ai_message(
    user_id: str,
    text: str,
    platform: str,
) -> Message:
    """
    Membuat message dari AI.
    """

    return Message(
        role=Role.ASSISTANT,
        user_id=user_id,
        text=text,
        platform=platform,
        timestamp=datetime.now(),
    )
