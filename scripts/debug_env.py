import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

print("API KEY ADA :", key is not None)
print("PANJANG KEY :", len(key) if key else 0)

if key:
    print("AWAL :", key[:8] + "...")
