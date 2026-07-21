from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Persona:
    """
    Merepresentasikan identitas AI Agent.

    Persona bersifat immutable sehingga identitas AI
    tidak berubah selama proses berjalan.
    """

    name: str
    role: str
    language: str
    communication_style: str
    principles: Tuple[str, ...]
