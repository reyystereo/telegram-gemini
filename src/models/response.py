from dataclasses import dataclass, field
from typing import Any


@dataclass
class Response:
    """
    Merepresentasikan hasil akhir yang dihasilkan AI.

    Saat ini hanya berisi text, namun dapat berkembang
    untuk mendukung tool calls, metadata, image,
    streaming, dan fitur lainnya.
    """

    text: str

    metadata: dict[str, Any] = field(default_factory=dict)

    tool_calls: list = field(default_factory=list)

    finish_reason: str = "completed"
