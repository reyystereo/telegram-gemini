from src.ai.providers.gemini import GeminiProvider

ai = GeminiProvider()

while True:

    prompt = input("You : ")

    if prompt.lower() == "exit":
        break

    answer = ai.generate(prompt)

    print("\nGemini :", answer)
    print()
