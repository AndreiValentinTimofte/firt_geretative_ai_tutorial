import os
from google import genai
from dotenv import load_dotenv

def simple_call():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents="Spiegami in una frase cos'è un LLM."
    )

    print(f"Risposta dell'Ai: {response.text}")


if __name__ == "__main__":
    simple_call()