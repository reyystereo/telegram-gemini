from src.conversation.manager import ConversationManager
from src.models.conversation import Conversation
from src.repositories.memory_repository import MemoryRepository


class InMemoryRepository(MemoryRepository):
    """
    Repository menggunakan RAM.
    """

    def __init__(
        self,
        conversation_manager: ConversationManager | None = None,
    ):

        self.conversation_manager = (
            conversation_manager
            or ConversationManager()
        )

    def get(
        self,
        user_id: str,
    ) -> Conversation:

        return self.conversation_manager.get(user_id)

    def clear(
        self,
        user_id: str,
    ) -> None:

        conversation = self.get(user_id)

        conversation.clear()
