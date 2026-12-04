import streamlit as st
from ingestion.indexer import ingest_pdf_documents
from rag.chain import answer_question
from rag.retriever import build_retriever
from utils.config import get_embeddings, get_llm, get_vectorstore
from rag.retriever import build_retriever

## this is the tab title and icon for the Streamlit app, and it sets the layout to "wide".
st.set_page_config(page_title="Organization Knowledge Assistant", page_icon="🌐", layout="wide")
## this is the main title and caption for the Streamlit app, which describes its purpose as a tool for indexing public webpages and asking questions grounded in their content.
st.title("🌐 Organization Knowledge Assistant")
st.caption("Index public company documents and ask questions grounded in their content.")

## this is the streamlit cache decorator that caches the results of the load_embeddings,
#  load_vectorstore, and load_llm functions
#  to improve performance by avoiding repeated loading of embeddings, vectorstore, and language model (LLM) resources.

@st.cache_resource
def load_embeddings():
    return get_embeddings()

@st.cache_resource
def load_vectorstore():
    return get_vectorstore(load_embeddings())

@st.cache_resource
def load_llm():
    return get_llm()


vectorstore = load_vectorstore()
llm = load_llm()
vectorstore = ingest_pdf_documents(vectorstore)
print(f'------------vectorstore-------------: {vectorstore}')
question= st.text_input("Enter your question here:", key="user_question")

if question:
    answer = answer_question(question, build_retriever(vectorstore), llm)
    st.write("Answer:", answer)
