from google import genai
from google.genai import types
from config import Config
from dotenv import load_dotenv
load_dotenv()

def test_embedding():
    client = genai.Client(
        api_key=Config.GEMINI_API_KEY,
        http_options={'api_version': 'v1beta'}
    )
    
    print(f"Testing with {Config.EMBEDDING_MODEL} and dimensionality 768...")
    result = client.models.embed_content(
        model=Config.EMBEDDING_MODEL,
        contents="What is the meaning of life?",
        config=types.EmbedContentConfig(output_dimensionality=768)
    )

    [embedding_obj] = result.embeddings
    embedding_length = len(embedding_obj.values)

    print(f"Length of embedding: {embedding_length}")
    if embedding_length == 768:
        print("SUCCESS: Embedding dimensionality matches!")
    else:
        print(f"FAILURE: Expected 768, got {embedding_length}")

if __name__ == "__main__":
    test_embedding()
