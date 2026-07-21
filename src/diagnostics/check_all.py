from src.diagnostics.check_env import run as check_env
from src.diagnostics.check_system import run as check_system
from src.diagnostics.check_provider import run as check_provider


print("=" * 50)
print("AI AGENT DIAGNOSTICS")
print("=" * 50)

check_system()

check_env()

check_provider()

print("\nDone.")
