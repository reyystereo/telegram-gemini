from src.core.version import APP_NAME, VERSION
from src.core.state import AppState
from src.interfaces.telegram.bot import TelegramBot


class Application:

    def __init__(self):

        self.state = AppState.CREATED

        self.telegram = TelegramBot()

        self.print_banner()

    def print_banner(self):

        print("=" * 50)
        print(APP_NAME)
        print(f"Version {VERSION}")
        print("=" * 50)

    def initialize(self):

        print("\n[1/3] Initializing Application...")

        self.state = AppState.INITIALIZED

    def start(self):

        if self.state != AppState.INITIALIZED:
            raise RuntimeError(
                "Application belum diinisialisasi."
            )

        print("[2/3] Starting Services...")

        self.state = AppState.RUNNING

    def run(self):

        if self.state != AppState.RUNNING:
            raise RuntimeError(
                "Application belum dijalankan."
            )

        print("[3/3] Application Ready.")

        self.telegram.run()

    def stop(self):

        if self.state == AppState.RUNNING:
            print("\nStopping Application...")

            self.state = AppState.STOPPING

    def shutdown(self):

        self.state = AppState.STOPPED

        print("Shutdown Complete.")
