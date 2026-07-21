from dotenv import load_dotenv
import os

from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("=" * 50)
print("Gemini Provider Diagnostic")
print("=" * 50)

if not api_key:
    print("❌ GEMINI_API_KEY tidak ditemukan")
    raise SystemExit

print("✅ API Key ditemukan")

try:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Say hello in Indonesian.",
    )

    print()
    print("✅ SUCCESS")
    print()
    print(response.text)

except Exception as e:
    print()
    print("❌ FAILED")
    print(type(e).__name__)
    print(e)
