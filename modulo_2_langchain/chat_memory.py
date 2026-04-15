import os
from dotenv import load_dotenv

# Importiamo il modello
from langchain_google_genai import ChatGoogleGenerativeAI
# Importiamo i 3 tipi di messaggio fondamentali di LangChain
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

def chat_con_memoria():
    load_dotenv()

    # 1. Inizializziamo il modello
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.7
    )

    # 2. La nostra "Memoria" è una semplice lista Python.
    # Iniziamo inserendo il primo messaggio: le regole di sistema.
    cronologia_chat = [
        SystemMessage(content="Sei un assistente amichevole. Rispondi in modo molto conciso (massimo 2 frasi).")
    ]

    print("🤖 Chatbot avviato! Scrivi 'esci' per terminare.\n")

    # 3. Creiamo un ciclo continuo per chattare
    while True:
        domanda = input("Tu: ")

        # Condizione di uscita
        if domanda.lower() == 'esci':
            print("Chat terminata. Ciao!")
            break

        # PASSO A: Aggiungiamo la domanda dell'utente alla cronologia
        cronologia_chat.append(HumanMessage(content=domanda))

        # PASSO B: Invece di mandare solo la domanda, mandiamo TUTTA LA CRONOLOGIA al modello
        risposta = llm.invoke(cronologia_chat)

        print(f"AI: {risposta.content}\n")

        # PASSO C: Aggiungiamo la risposta dell'AI alla cronologia, così se la ricorderà al prossimo giro!
        cronologia_chat.append(AIMessage(content=risposta.content))
        print(f"\n ###############LISTA MESSAGGI#############")
        for cronologia in cronologia_chat:
            print(f"{type(cronologia).__name__}:{cronologia.content}")

# Eseguiamo la funzione
if __name__ == "__main__":
    chat_con_memoria()