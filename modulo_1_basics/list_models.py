import os
from google import genai
from dotenv import load_dotenv


def esplora_modelli():
    load_dotenv()

    # Inizializziamo il client come abbiamo imparato
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    print("Interrogo i server di Google per i modelli disponibili...\n")

    # Il client ha un metodo .list() che ci restituisce tutti i modelli a cui hai accesso
    modelli = client.models.list()

    # Stampiamo il nome di ciascun modello in un elenco puntato
    for modello in modelli:
        print(f"- {modello.name}")


if __name__ == "__main__":
    esplora_modelli()