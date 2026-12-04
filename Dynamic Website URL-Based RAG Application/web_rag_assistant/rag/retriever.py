def build_retriever(vectorstore, k: int = 4):
    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k},
    )
## this function takes a vectorstore and an integer k as input, 
# and returns a retriever object that can be used to retrieve the top k most similar documents from the vectorstore based on a given query. 
# The search_type is set to "similarity", which means that the retriever will use a similarity-based search algorithm to 
# find the most relevant documents. 
# The search_kwargs parameter allows for additional search parameters to be specified, in this case, the number of top results to return (k).