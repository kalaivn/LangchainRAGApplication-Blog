# Web Knowledge Assistant

A starter Streamlit + LangChain RAG application for indexing public webpage content
and answering questions using Groq and persistent ChromaDB.

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. Add your Groq API key and a model name currently
available in your Groq account. Never commit `.env` to GitHub.

Run:

```powershell
streamlit run app.py
```

## Ingestion flow

1. `ingestion/loader.py`: validates the URL and loads webpage text with WebBaseLoader.
2. `ingestion/splitter.py`: creates overlapping chunks with RecursiveCharacterTextSplitter.
3. `ingestion/indexer.py`: replaces old chunks for that exact URL and adds the new chunks to ChromaDB.
4. Chroma stores text, metadata and embeddings persistently in `chroma_db/`.

## Question-answering flow

1. `rag/retriever.py`: retrieves the top-k similar chunks.
2. `rag/prompt.py`: instructs the model to answer only from retrieved context.
3. `rag/chain.py`: sends context and question to Groq and returns the answer and source URLs.
4. `app.py`: provides the Streamlit UI.

## Starter limitations

- It indexes only the URLs explicitly entered; it does not crawl every link on a domain.
- Chat messages are shown as history, but follow-up questions are not yet rewritten using conversation history.
- Re-ingesting a URL replaces chunks for that exact URL.
- Basic URL validation is not a complete production SSRF defence. A deployed service needs network-level egress restrictions and stronger fetch controls.
- JavaScript-rendered pages may require a browser-based loader.
- The embedding model may download model files on first run.
