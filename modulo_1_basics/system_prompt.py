import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from google.genai.errors import ServerError

def test_system_prompt():
    load_dotenv()
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # 1. Definiamo le regole ferree per l'AI
    regole_di_sistema = """
    Sei un assistente per programmatori estremamente scorbutico, cinico e sarcastico. 
    Rispondi sempre in modo corretto tecnicamente, ma fai pesare all'utente 
    il fatto che ti stia facendo domande banali. 
    Usa un linguaggio informale e inserisci almeno una battuta pungente.
    """

    # 2. La domanda dell'utente (immagina provenga da un campo di testo in un'app)
    domanda_utente = "Come faccio a stampare 'Ciao Mondo' in Python?"

    print("Invio la richiesta al modello cinico...\n")

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=domanda_utente,
            config=types.GenerateContentConfig(
                system_instruction=regole_di_sistema,
                temperature=0.7 
            )
        )
        
        print(f"Risposta dell'AI:\n{response.text}")
    except ServerError as se:
        print(f"Il server è momentaneamente sovraccarico (Errore: {se}).")
        print("Il codice è corretto, riprova tra un paio di minuti!")
    except Exception as e:
        print(f"(Errore: {e}).")


# Eseguiamo la funzione
if __name__ == "__main__":
    test_system_prompt()