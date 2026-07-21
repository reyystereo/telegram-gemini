from abc import ABC, abstractmethod

from src.models.conversation import Conversation


class MemoryRepository(ABC):
    """
    Contract untuk penyimpanan memory.
    """

    @abstractmethod
    def get(
        self,
        user_id: str,
    ) -> Conversation:
        """Mengambil conversation berdasarkan user."""

    @abstractmethod
    def clear(
        self,
        user_id: str,
    ) -> None:
        """Menghapus conversation user."""
