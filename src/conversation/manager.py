from src.models.conversation import Conversation


class ConversationManager:
    """
    Menyimpan seluruh conversation yang sedang aktif.

    Saat ini menggunakan RAM.

    Ke depannya dapat diganti dengan:
    - SQLite
    - PostgreSQL
    - Redis
    - Vector Database

    tanpa mengubah Agent.
    """

    def __init__(self):
        self._conversations: dict[str, Conversation] = {}

    def get(self, user_id: str) -> Conversation:

        if user_id not in self._conversations:
            self._conversations[user_id] = Conversation()

        return self._conversations[user_id]

    def clear(self, user_id: str) -> None:

        self._conversations.pop(user_id, None)
