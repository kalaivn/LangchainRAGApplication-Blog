from langchain_core.output_parsers import StrOutputParser
from rag.prompt import RAG_PROMPT

## This function takes a question, a retriever, and a language model (LLM) as input.
# It uses the retriever to find relevant documents based on the question,
# constructs a context from those documents, and then uses the LLM to generate an answer based on the context and the question. 
# The function returns the generated answer along with a list of source URLs from the retrieved documents. 
# If no relevant documents are found, it returns a message indicating that no information was found and an empty list of source URLs.
def answer_question(question: str, retriever, llm):
    documents = retriever.invoke(question)
    if not documents:
        return "I could not find relevant information in the indexed website content.", []

    context_parts, source_urls = [], []
    for document in documents:
        source = document.metadata.get("source", "Unknown source")
        context_parts.append(f"Source: {source}\nContent:\n{document.page_content}")
        if source not in source_urls:
            source_urls.append(source)

    chain = RAG_PROMPT | llm | StrOutputParser()
    answer = chain.invoke({
        "context": "\n\n---\n\n".join(context_parts),
        "question": question,
    })
    return answer, source_urls
