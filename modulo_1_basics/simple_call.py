import os
import google.generativeai as genai
from dotenv import load_dotenv

def simple_call():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-1.5-falsh')

    response = model.generate_content("Spiegami in una frase cos'è un LLM.")

    print(f"Risposta dell'Ai: {response.text}")

    