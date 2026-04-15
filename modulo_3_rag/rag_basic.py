import os
from dotenv import load_dotenv

# Librerie per RAG
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def esegui_rag():
    load_dotenv()
    
    print("1. Leggo il documento aziendale...")
    loader = TextLoader("modulo_3_rag/info_aziendali.txt", encoding="utf-8")
    documento = loader.load()

    print("2. Suddivido il testo in frammenti...")
    # Tagliamo il testo in pezzi da 150 caratteri. L'overlap (sovrapposizione) 
    # serve a non tagliare le frasi a metà perdendo il senso.
    splitter = RecursiveCharacterTextSplitter(chunk_size=150, chunk_overlap=20)
    frammenti = splitter.split_documents(documento)

    print("3. Creo il database vettoriale (Embedding)...")
    # Usiamo un modello specifico di Google fatto apposta per trasformare testo in numeri
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    # Inseriamo i frammenti tradotti in numeri nel database FAISS
    vectorstore = FAISS.from_documents(frammenti, embeddings)

    print("4. Configuro il Retriever (Motore di ricerca)...")
    # Diciamo al database di restituirci i 2 frammenti più rilevanti per la nostra domanda
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

    print("5. Preparo l'AI e la Catena LCEL...\n")
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0) # Temp 0: vogliamo fatti, non creatività

    prompt = PromptTemplate.from_template(
        """Usa le informazioni fornite nel seguente Contesto per rispondere alla domanda. 
        Se l'informazione non è nel contesto, rispondi 'Non ho questa informazione'.
        
        Contesto: {context}
        
        Domanda: {question}"""
    )

    # Una funzioncina per unire i frammenti di testo trovati
    def formatta_documenti(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    # LA MAGIA: La catena LCEL completa
    # 1. Prende la domanda
    # 2. Usa il retriever per pescare dal DB e formatta il testo (context)
    # 3. Passa la domanda intatta (RunnablePassthrough)
    # 4. Inserisce tutto nel prompt
    # 5. Manda all'LLM
    # 6. Pulisce l'output
    rag_chain = (
        {"context": retriever | formatta_documenti, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    # Facciamo la nostra domanda!
    domanda_utente = "Quanti giorni di ferie mi spettano e come funziona per i pasti in trasferta?"
    print(f"👤 Tu: {domanda_utente}")
    
    risposta = rag_chain.invoke(domanda_utente)
    print(f"🤖 AI: {risposta}")

if __name__ == "__main__":
    esegui_rag()