from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader

def load_pdf_documents(pdf_directory):
    loader = DirectoryLoader(pdf_directory, glob="*.pdf", loader_cls=PyPDFLoader)
    return loader.load()

