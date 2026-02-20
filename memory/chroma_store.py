import chromadb
from chromadb.utils import embedding_functions
from google import genai
from google.genai import types
import uuid
from config import Config

class GoogleGenAIEmbeddingFunction(embedding_functions.EmbeddingFunction):
    def __init__(self, api_key, model_name):
        try:
            # text-embedding-004 is most stable on v1
            self.client = genai.Client(
                api_key=api_key,
                http_options={'api_version': 'v1beta'}
            )
            self.model_name = model_name
        except Exception as e:
            print(f"Error initializing Embedding Client: {e}")
            raise e

    def __call__(self, input: list[str]) -> list[list[float]]:
        try:
            # Using the exact configuration pattern from your snippet
            response = self.client.models.embed_content(
                model=self.model_name,
                contents=input,
                config=types.EmbedContentConfig(
                    task_type='RETRIEVAL_DOCUMENT',
                    output_dimensionality=768
                )
            )
            if not response or not response.embeddings:
                return [[0.0] * 768 for _ in input] 
            
            return [e.values for e in response.embeddings]
        except Exception as e:
            error_msg = str(e).lower()
            if "not_found" in error_msg:
                print(f"Model {self.model_name} not found in v1. Trying v1beta fallback...")
                try:
                    beta_client = genai.Client(api_key=self.client.api_key, http_options={'api_version': 'v1beta'})
                    response = beta_client.models.embed_content(
                        model=self.model_name,
                        contents=input,
                        config=types.EmbedContentConfig(output_dimensionality=768)
                    )
                    return [e.values for e in response.embeddings]
                except:
                    pass
            
            print(f"Error during embedding generation: {e}")
            return [[0.0] * 768 for _ in input]

class ChromaStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=Config.CHROMA_PERSIST_DIR)
        
        if Config.GEMINI_API_KEY:
            self.emb_fn = GoogleGenAIEmbeddingFunction(
                api_key=Config.GEMINI_API_KEY,
                model_name=Config.EMBEDDING_MODEL
            )
        else:
            self.emb_fn = embedding_functions.DefaultEmbeddingFunction()
            
        self.collection = self.client.get_or_create_collection(
            name="research_memory",
            embedding_function=self.emb_fn
        )

    def add_summary(self, summary: str, metadata: dict):
        id = str(uuid.uuid4())
        self.collection.add(
            documents=[summary],
            metadatas=[metadata],
            ids=[id]
        )
        return id

    def query_memory(self, query: str, n_results: int = 3):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results['documents'][0] if results['documents'] else []
