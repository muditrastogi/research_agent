from tools.llm import call_gemini
from orchestration.state import AgentState
from memory.chroma_store import ChromaStore

def summarize_node(state: AgentState):
    """
    Synthesizes search results and memory into a draft report.
    """
    print("--- [Summarizer] ---")
    
    query = state['user_query']
    plan = state['plan']
    results = state['search_results']
    
    # Format results for prompt
    context = "\n".join([f"Source: {r['url']}\nContent: {r['content']}" for r in results])
    
    # Retrieve from memory (past iterations or related)
    try:
        store = ChromaStore()
        past_memory = store.query_memory(query)
        memory_context = "\n".join(past_memory) if past_memory else "No past memory found."
    except Exception as e:
        print(f"Warning: Memory retrieval failed: {e}")
        memory_context = "Memory retrieval unavailable."

    prompt = f"""
    You are a Research Summarizer. Synthesize the following information into a structured report.
    
    USER QUERY: {query}
    PLAN: {plan}
    
    SEARCH RESULTS:
    {context}
    
    PAST MEMORY/DRAFTS:
    {memory_context}
    
    CRITIQUE FROM PREVIOUS STEP (IF ANY): {state.get('self_critique', 'N/A')}
    
    Provide a comprehensive markdown report.
    """
    
    response, meta = call_gemini(prompt)
    
    state['final_report'] = response
    state['metadata']['summarizer'] = meta
    
    return state
