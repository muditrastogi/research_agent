import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "chroma_db")
    
    # Model configuration
    GEMINI_MODEL = "gemini-3-flash-preview"
    EMBEDDING_MODEL = "gemini-embedding-001"
    
    # Orchestration configuration
    MAX_ITERATIONS = 3
    MIN_COMPLETENESS_SCORE = 5
