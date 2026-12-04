from langchain_core.output_parsers import StrOutputParser
from rag.prompt import RAG_PROMPT

def answer_question(question: str, retriever, llm):
    documents = retriever.invoke(question)
    if not documents:
        return "I could not find relevant information in the indexed website content.", []


    chain = RAG_PROMPT | llm | StrOutputParser()
    answer = chain.invoke({"context": "\n\n".join([doc.page_content for doc in documents]), "question": question})
    print("documents", documents)
    return answer