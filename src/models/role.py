from enum import Enum


class Role(str, Enum):
    """
    Universal conversation roles.

    Digunakan di seluruh framework untuk membedakan
    siapa pengirim sebuah Message.
    """

    SYSTEM = "system"

    USER = "user"

    ASSISTANT = "assistant"

    TOOL = "tool"
