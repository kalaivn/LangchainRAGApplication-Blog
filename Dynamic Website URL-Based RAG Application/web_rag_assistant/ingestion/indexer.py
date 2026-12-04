from ingestion.loader import load_website
from ingestion.splitter import split_documents

## this function takes a URL and a vectorstore as input, loads the website content, 
# splits it into chunks, and indexes those chunks in the vectorstore.
# It also replaces any previously indexed chunks for that URL in the vectorstore.
def ingest_website(url: str, vectorstore):
    """Load, split, and index a URL; replace previously indexed chunks for that URL."""
    documents = load_website(url)
    chunks = split_documents(documents)
    if not chunks:
        raise ValueError("The webpage did not contain extractable text.")

    existing = vectorstore.get(where={"source": url})
    existing_ids = existing.get("ids", [])
    if existing_ids:
        vectorstore.delete(ids=existing_ids)

    vectorstore.add_documents(chunks)
    return {"pages": len(documents), "chunks": len(chunks)}
