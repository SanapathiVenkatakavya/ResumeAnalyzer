from rag.vector_store import load_vector_store

def get_retriever(index_name="resume_index", k=4):
    """
    Returns a retriever interface from the FAISS vector store.
    """
    vector_store = load_vector_store(index_name)
    if not vector_store:
        return None
        
    return vector_store.as_retriever(search_kwargs={"k": k})

def retrieve_context(query, index_name="resume_index"):
    """
    Retrieves context for a given query.
    """
    retriever = get_retriever(index_name)
    if not retriever:
        return ""
        
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    return context
