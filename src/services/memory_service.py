from src.models.conversation import Conversation

from src.repositories.in_memory_repository import InMemoryRepository
from src.repositories.memory_repository import MemoryRepository


class MemoryService:
    """
    Business layer untuk memory.

    MemoryService tidak peduli bagaimana
    memory disimpan.

    Detail penyimpanan diserahkan kepada
    MemoryRepository.
    """

    def __init__(
        self,
        repository: MemoryRepository | None = None,
    ):

        self.repository = (
            repository
            or InMemoryRepository()
        )

    def get(
        self,
        user_id: str,
    ) -> Conversation:

        return self.repository.get(user_id)

    def clear(
        self,
        user_id: str,
    ) -> None:

        self.repository.clear(user_id)
