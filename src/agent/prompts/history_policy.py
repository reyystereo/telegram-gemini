from src.models.conversation import Conversation
from src.models.message import Message


DEFAULT_HISTORY_LIMIT = 20


def select_messages(
    conversation: Conversation | None,
    limit: int = DEFAULT_HISTORY_LIMIT,
) -> list[Message]:
    """
    Memilih message yang akan
    dikirim ke Prompt.

    Saat ini menggunakan
    Sliding Window sederhana.
    """

    if conversation is None:
        return []

    messages = conversation.messages

    if len(messages) <= limit:
        return messages.copy()

    return messages[-limit:]
