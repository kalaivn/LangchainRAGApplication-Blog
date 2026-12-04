from langchain_text_splitters import RecursiveCharacterTextSplitter

## This function takes a list of documents and splits them into smaller chunks based
#  on the specified chunk size and overlap. 
# It uses the RecursiveCharacterTextSplitter from langchain_text_splitters to perform the splitting. 
# The function also adds a "chunk_index" metadata field to each chunk to indicate its position in the original document. 
# If the chunk size is less than or equal to zero,
#  or if the chunk overlap is negative or greater than or equal to the chunk size, it raises a ValueError.
def split_documents(documents, chunk_size: int = 1000, chunk_overlap: int = 200):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be >= 0 and smaller than chunk_size.")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        add_start_index=True,
    )
    chunks = splitter.split_documents(documents)
    print(f"chunks: {chunks}")  # Debugging line to show the resulting chunks
    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_index"] = index

    print(f"chunks with metadata: {chunks}")  # Debugging line to show the chunks with added metadata
    return chunks
