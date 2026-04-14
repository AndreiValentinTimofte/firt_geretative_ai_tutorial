import os
from dotenv import load_dotenv

# Importiamo i 3 "mattoncini" di LangChain
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

def prima_catena():
    load_dotenv()

    # 1. Il Modello (LLM)
    # LangChain ha una sua classe (ChatGoogleGenerativeAI) per interfacciarsi con Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.5
    )

    # 2. Il Prompt Template
    # Creiamo un prompt dinamico inserendo le variabili tra parentesi graffe {}
    prompt = PromptTemplate.from_template(
        "Sei un esperto di {argomento}. Spiega il concetto di {concetto} in modo semplice e in massimo 2 frasi."
    )

    # 3. L'Output Parser
    # Serve a convertire l'oggetto complesso restituito dall'LLM in una semplice stringa di testo
    parser = StrOutputParser()

    # 4. LA CATENA (LCEL)
    # Il simbolo della "pipe" (|) collega i mattoncini. 
    # L'output del primo diventa l'input del secondo, e così via.
    chain = prompt | llm | parser

    # 5. Esecuzione (Invoke)
    print("Eseguo la catena LangChain...\n")
    
    # Passiamo le variabili per riempire i "buchi" del template
    risultato = chain.invoke({
        "argomento": "Programmazione Python",
        "concetto": "Dizionari (Dictionary)"
    })

    print(risultato)

# Eseguiamo la funzione
prima_catena()