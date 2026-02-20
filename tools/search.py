import os
from tavily import TavilyClient
from config import Config

def search_tavily(query: str):
    """
    Search the web using Tavily API.
    Returns top 5 results with structured content.
    """
    if not Config.TAVILY_API_KEY:
        print("Tavily API key not found. Returning mock data.")
        return [
            {
                "title": f"Mock result for {query}",
                "url": "https://example.com",
                "content": f"This is a mock search result for the query: {query}. Please provide a Tavily API key for real search."
            }
        ]

    try:
        tavily = TavilyClient(api_key=Config.TAVILY_API_KEY)
        response = tavily.search(query=query, search_depth="advanced", max_results=5)
        
        results = []
        for result in response.get('results', []):
            results.append({
                "title": result.get('title'),
                "url": result.get('url'),
                "content": result.get('content')
            })
        return results
    except Exception as e:
        print(f"Error calling Tavily: {e}")
        return []
