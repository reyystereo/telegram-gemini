from dataclasses import dataclass, field


@dataclass
class Context:
    """
    Membawa seluruh informasi yang dibutuhkan Agent
    selama memproses satu permintaan pengguna.
    """

    user_id: str
    platform: str
    message: str

    history: list = field(default_factory=list)
    memory: list = field(default_factory=list)
