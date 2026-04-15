import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Setup della pagina Web
load_dotenv()
st.set_page_config(page_title="HR Assistant AI", page_icon="🤖")
st.title("Sistema di Ricerca Documentale AI")
st.write("Fai una domanda sulle policy aziendali (ferie, rimborsi, orari).")

# 2. Inizializzazione RAG (usiamo st.cache_resource per non ricaricare il file a ogni click)
@st.cache_resource
def setup_rag():
    loader = TextLoader("modulo_3_rag/info_aziendali.txt", encoding="utf-8")
    frammenti = RecursiveCharacterTextSplitter(chunk_size=150, chunk_overlap=20).split_documents(loader.load())
    vectorstore = FAISS.from_documents(frammenti, GoogleGenerativeAIEmbeddings(model="gemini-embedding-001"))
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    prompt = PromptTemplate.from_template("Contesto: {context}\n\nDomanda: {question}\n\nRispondi usando solo il contesto.")
    
    return ({"context": retriever | (lambda docs: "\n\n".join(doc.page_content for doc in docs)), "question": RunnablePassthrough()} | prompt | llm | StrOutputParser())

rag_chain = setup_rag()

# 3. Interfaccia utente interattiva
domanda_utente = st.text_input("La tua domanda:")

if st.button("Cerca Risposta") and domanda_utente:
    with st.spinner("Sto consultando i documenti..."):
        risposta = rag_chain.invoke(domanda_utente)
        st.success("Trovato!")
        st.info(risposta)