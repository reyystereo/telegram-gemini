from enum import Enum


class AppState(Enum):
    """
    Menyimpan semua state yang mungkin dimiliki aplikasi.
    """

    CREATED = "created"

    INITIALIZED = "initialized"

    RUNNING = "running"

    STOPPING = "stopping"

    STOPPED = "stopped"
