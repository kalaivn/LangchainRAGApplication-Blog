Local PDF-Based RAG Application Using LangChain and ChromaDB

Overview

This project demonstrates a simple Retrieval-Augmented Generation (RAG) application built using LangChain, Python, and ChromaDB.

The application allows users to ask questions based on PDF documents stored in a local folder. Instead of sending the entire document to an LLM, the application retrieves relevant document chunks from a locally persisted vector database and uses them as context to generate answers.

The primary objective of this project is to understand the end-to-end implementation of a document-based RAG pipeline, including document ingestion, text splitting, embedding generation, vector storage, retrieval, and response generation.

Architecture and Workflow

The application follows these steps:

1. Document Ingestion: Load PDF documents from a predefined local folder using document loaders.
2. Text Splitting: Split the extracted document content into smaller, manageable chunks using text splitters.
3. Embedding Generation: Convert the text chunks into numerical vector representations using an embedding model.
4. Vector Storage: Store the generated embeddings in a persistent ChromaDB vector database.
5. Document Retrieval: Retrieve relevant chunks from ChromaDB based on the user's question.
6. Response Generation: Pass the retrieved context and user query to the LLM to generate a context-aware response.

Key Components

Component| Purpose
Document Loader| Loads and extracts content from local PDF files
Text Splitter| Divides large documents into smaller chunks
Embeddings| Converts text chunks into vector representations
ChromaDB| Stores and retrieves document embeddings
Retriever| Finds relevant document chunks based on user queries
Prompt Template| Structures the instructions and retrieved context
LLM| Generates answers using the retrieved information

Project Structure

Local-PDF-Based-RAG/
│
├── groundingSources/
│   └── attention.pdf
│
├── chroma_db/
│   └── Persisted Vector Database
│
├── ingestion/
│   ├── loader.py
│   ├── splitter.py
│   └── indexer.py
│
├── rag/
│   ├── chain.py
│   ├── prompt.py
│   └── retriever.py
│
├── utils/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

Implementation Approach

1. Document Ingestion

PDF documents are maintained in a local folder. The document loader reads the PDF files and extracts their textual content into LangChain Document objects.

2. Text Splitting

The extracted content is divided into smaller chunks using a text splitter. Chunk size and chunk overlap help control how document content is divided while retaining contextual continuity.

3. Embedding Generation and Vector Storage

Each text chunk is converted into a vector representation using an embedding model.

These embeddings are stored in ChromaDB, which acts as the vector database for the application.

ChromaDB persistence allows the vector database to be reused across application runs without recreating the entire index every time.

4. Retrieval and Response Generation

When a user submits a question:

- The query is converted into an embedding.
- ChromaDB searches for relevant document chunks.
- The retriever returns the relevant context.
- The prompt template combines the retrieved context with the user's question.
- The LLM generates a response based on the supplied context.

Installation and Setup

Prerequisites

- Python 3.10 or later
- VS Code or Jupyter Notebook
- Required API credentials for the selected LLM and embedding providers

Step 1: Clone the Repository

git clone <your-github-repository-url>
cd Local-PDF-Based-RAG

Step 2: Create a Virtual Environment

python -m venv .venv
.venv\Scripts\activate

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Configure Environment Variables

Create a ".env" file using ".env.example" as a reference and configure the required API credentials and model settings.

Do not commit API keys or secrets to GitHub.

Step 5: Add PDF Documents

Place your PDF documents inside the "groundingSources" folder.

Step 6: Run the Application

streamlit run app.py

Key Learning Outcomes

Through this implementation, I explored:

- Building a document-based RAG pipeline using LangChain.
- Loading and processing locally stored PDF documents.
- Understanding document chunking and embeddings.
- Creating and persisting a ChromaDB vector database.
- Implementing similarity-based document retrieval.
- Connecting retrieved context with an LLM using prompt templates.
- Understanding how a RAG application can reuse an existing vector index across multiple queries.

Conclusion

This project helped me understand how individual LangChain components work together to build a practical RAG application.

It also provided hands-on experience in building a persistent vector database, retrieving relevant information from PDF documents, and generating context-aware answers using an LLM.