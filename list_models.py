from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

def list_supported_models():
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    print("--- Listing Models ---")
    try:
        for model in client.models.list():
            print(f"Name: {model.name}, Supported Actions: {model.supported_actions}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    list_supported_models()
