from dataclasses import dataclass
from datetime import datetime

from src.models.role import Role


@dataclass
class Message:
    """
    Universal message model.

    Semua platform diubah menjadi object Message
    sebelum diproses AI.
    """

    role: Role

    user_id: str

    text: str

    platform: str

    timestamp: datetime
