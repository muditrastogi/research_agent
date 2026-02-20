from memory.chroma_store import ChromaStore
from orchestration.state import AgentState

def memory_node(state: AgentState):
    """
    Saves the current report draft to Chroma memory.
    """
    print("--- [Memory Writer] ---")
    
    report = state['final_report']
    query = state['user_query']
    
    try:
        store = ChromaStore()
        mem_id = store.add_summary(report, {"query": query, "iteration": state.get('current_iteration', 0)})
        
        if 'memory_ids' not in state:
            state['memory_ids'] = []
        state['memory_ids'].append(mem_id)
    except Exception as e:
        print(f"Warning: Memory write failed: {e}")
        if 'memory_ids' not in state:
            state['memory_ids'] = []
    
    return state
