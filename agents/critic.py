from tools.llm import call_gemini
from orchestration.state import AgentState

def critic_node(state: AgentState):
    """
    Evaluates the quality of the research report.
    """
    print("--- [Critic] ---")
    
    report = state['final_report']
    query = state['user_query']
    
    prompt = f"""
    You are a Research Critic. Evaluate the following report for completeness and depth.
    
    USER QUERY: {query}
    REPORT: {report}
    
    Your output MUST follow this structure:
    SELF-CRITIQUE:
    * Completeness Score: (0-10)
    * Depth Score: (0-10)
    * Missing Areas: (What's missing?)
    * Revision Required: (true/false)
    """
    
    response, meta = call_gemini(prompt)
    
    state['self_critique'] = response
    state['metadata']['critic'] = meta
    
    return state
