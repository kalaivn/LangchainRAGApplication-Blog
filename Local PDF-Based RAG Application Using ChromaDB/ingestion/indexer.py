from ingestion.loader import load_pdf_documents
from ingestion.splitter import split_documents
import os
from dotenv import load_dotenv
load_dotenv()


def ingest_pdf_documents(vectorstore):

    pdf_directory = os.getenv('Local_Grounding_Source')
    documents = load_pdf_documents(pdf_directory)
    split_docs = split_documents(documents)

    
    vectorstore.add_documents(split_docs)
    return vectorstore