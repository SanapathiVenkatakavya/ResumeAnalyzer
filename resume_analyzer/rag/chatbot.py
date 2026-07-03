import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from rag.retriever import get_retriever

def get_llm():
    """
    Returns the LLM instance.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)

def build_rag_chain(index_name="resume_index"):
    """
    Builds the RAG chain for answering questions based on context.
    """
    retriever = get_retriever(index_name)
    if not retriever:
        return None
        
    llm = get_llm()
    
    template = """You are an AI Career Coach and Resume Analyst.
Answer the user's question based on the provided context (Resume/Job Description).
If you cannot answer the question from the context, state that clearly, but try to give helpful career advice if relevant.

Context:
{context}

Question: {question}

Helpful Answer:"""
    
    prompt = ChatPromptTemplate.from_template(template)
    
    def format_docs(docs):
        return "\n\n".join([d.page_content for d in docs])
        
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain

def chat_with_document(query, index_name="resume_index"):
    """
    Function to handle RAG queries.
    """
    chain = build_rag_chain(index_name)
    if not chain:
        return "Sorry, I couldn't find any document context. Please process a resume or JD first."
        
    response = chain.invoke(query)
    return response
