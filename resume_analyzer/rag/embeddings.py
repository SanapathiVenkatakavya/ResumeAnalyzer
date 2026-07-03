import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings


load_dotenv()

def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
'''def get_embeddings():
    """
    Returns the Google Generative AI Embeddings instance.
    Uses models/embedding-001 by default.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in environment variables.")
        
    return GoogleGenerativeAIEmbeddings(model="models/embedding-004", google_api_key=api_key)'''
