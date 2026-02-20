from google import genai
from google.genai import types
from config import Config
import time

def call_gemini(prompt: str, system_instruction: str = None):
    """
    Utility function to call Gemini API using the new google.genai SDK.
    Returns the response text and usage metadata.
    """
    if not Config.GEMINI_API_KEY:
        return "GEMINI_API_KEY not found. Please check your .env file.", {"tokens": 0, "latency": 0}

    try:
        # Use v1beta for Gemini 2.0 and latest features
        client = genai.Client(
            api_key=Config.GEMINI_API_KEY,
            http_options={'api_version': 'v1beta'}
        )
        
        start_time = time.time()
        
        config = None
        if system_instruction:
            config = types.GenerateContentConfig(system_instruction=system_instruction)

        response = client.models.generate_content(
            model=Config.GEMINI_MODEL,
            contents=prompt,
            config=config
        )
        latency = time.time() - start_time
        
        # Token usage is available in the response object
        token_usage = response.usage_metadata.total_token_count if response.usage_metadata else (len(response.text) // 4)
        
        return response.text, {"tokens": token_usage, "latency": round(latency, 2)}
    except Exception as e:
        print(f"Error calling Gemini: {e}")
        return f"Error: {str(e)}", {"tokens": 0, "latency": 0}
