import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings

## This module provides utility functions for configuring and initializing the vectorstore, 
# embeddings, and language model (LLM) used in the web RAG assistant. 
# It loads environment variables from a .env file, sets up the Chroma vectorstore, 
# initializes the HuggingFace embeddings, and configures the Groq LLM with the necessary API key and model name.

load_dotenv()
BASE_DIR = Path(__file__).resolve().parents[1]
CHROMA_DIR = BASE_DIR / os.getenv("CHROMA_PERSIST_DIRECTORY", "chroma_db")
COLLECTION_NAME = os.getenv("CHROMA_COLLECTION_NAME", "web_knowledge")


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"),
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def get_vectorstore(embeddings):
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR),
    )


def get_llm():
    api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv("GROQ_MODEL")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")
    if not model_name:
        raise ValueError("GROQ_MODEL is missing. Set a model available to your Groq account.")
    return ChatGroq(groq_api_key=api_key, model=model_name, temperature=0)
