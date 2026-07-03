import os
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag.embeddings import get_embeddings
from utils.constants import VECTOR_DB_DIR
def create_vector_store(text_chunks, index_name="resume_index"):
    """
    Creates a FAISS vector store from text chunks.
    """
    embeddings = get_embeddings()
    vector_store = FAISS.from_texts(text_chunks, embeddings)
    
    # Save the index
    save_path = os.path.join(VECTOR_DB_DIR, index_name)
    vector_store.save_local(save_path)
    return vector_store

def load_vector_store(index_name="resume_index"):
    """
    Loads an existing FAISS vector store.
    """
    embeddings = get_embeddings()
    save_path = os.path.join(VECTOR_DB_DIR, index_name)
    
    if os.path.exists(save_path):
        return FAISS.load_local(save_path, embeddings, allow_dangerous_deserialization=True)
    return None

def process_document_to_store(text, index_name="resume_index", chunk_size=1000, chunk_overlap=200):
    """
    Splits text into chunks and creates/updates a vector store.
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    
    chunks = text_splitter.split_text(text)
    if not chunks:
        return None
        
    return create_vector_store(chunks, index_name)
