from tools.search import search_tavily
from orchestration.state import AgentState
import json

def search_node(state: AgentState):
    """
    Executes searches based on the plan.
    """
    print("--- [Searcher] ---")
    
    plan = state['plan']
    # Extract sub-questions or keywords for search
    # For simplicity, we use the main query + specific bits from plan if we could, 
    # but here we'll just search for the main query to keep it robust.
    
    query = state['user_query']
    results = search_tavily(query)
    
    state['search_results'] = results
    
    return state
