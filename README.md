# 🚀 AI Learning Journey: Dalle Basi alla RAG

Questo repository documenta il mio percorso pratico nello sviluppo di applicazioni software basate su **Generative AI** e **Large Language Models (LLMs)**. 
Attraverso una serie di moduli progressivi, il progetto dimostra l'implementazione di concetti chiave richiesti dal mercato per il ruolo di AI Developer / AI Engineer.

## 🛠 Tecnologie Utilizzate
* **Linguaggio:** Python
* **LLM Provider:** Google Gemini API (`gemini-2.5-flash`, `gemini-embedding-001`)
* **Framework AI:** LangChain (inclusa sintassi LCEL)
* **Vector Database:** FAISS (Facebook AI Similarity Search)
* **Frontend UI:** Streamlit

---

## 📁 Struttura del Progetto

Il percorso è suddiviso in 3 moduli incrementali:

### 🟢 Modulo 1: Basics & API Integration (`modulo_1_basics/`)
Fondamenti di interazione con le API dei modelli generativi.
* Autenticazione sicura tramite variabili d'ambiente (`.env`).
* Invocazione base di un LLM e gestione della configurazione (es. *Temperature*).
* Progettazione avanzata dei prompt separando le direttive di sistema (`System Prompt`) dall'input utente.
* Gestione delle eccezioni di rete e deprecazione dei modelli (es. try-except per Errori 503).

### 🟡 Modulo 2: LangChain Core (`modulo_2_langchain/`)
Sviluppo di logiche AI strutturate tramite il framework standard di mercato.
* Creazione di pipeline sequenziali utilizzando il LangChain Expression Language (LCEL).
* Utilizzo di `PromptTemplate` e `OutputParser` per estrarre dati puliti dal modello.
* Implementazione della **Memoria Conversazionale**: gestione dello storico dei messaggi (`HumanMessage`, `AIMessage`) per creare un agente in grado di contestualizzare le risposte su turni multipli.

### 🔴 Modulo 3: Retrieval-Augmented Generation (RAG) (`modulo_3_rag/`)
Sviluppo di un sistema documentale intelligente per superare i limiti di conoscenza nativa dell'LLM.
* **Ingestion:** Caricamento e suddivisione (chunking) di documenti testuali privati.
* **Embedding & Storage:** Vettorizzazione del testo e archiviazione semantica tramite database FAISS.
* **Retrieval & UI:** Applicazione Web interattiva (creata con Streamlit) in cui l'utente può interrogare le policy aziendali. L'AI recupera il contesto rilevante dal database e formula risposte basate esclusivamente sui dati forniti.

---
