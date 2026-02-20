from tools.llm import call_gemini
from orchestration.state import AgentState

def planner_node(state: AgentState):
    """
    Analyzes the user query and generates a research plan.
    """
    print(f"--- [Planner] --- Iteration: {state.get('current_iteration', 0)}")
    
    query = state['user_query']
    
    prompt = f"""
    You are a Research Planner. Analyze the user's query and create a structured research plan.
    
    USER QUERY: {query}
    
    Your plan MUST follow this structure:
    PLAN:
    * Main Objective: (One sentence defining the goal)
    * Sub-questions: (3-5 specific questions to answer)
    * Required Information: (Bullet points of key data points needed)
    """
    
    response, meta = call_gemini(prompt)
    
    # Update state
    state['plan'] = response
    state['metadata']['planner'] = meta
    state['current_iteration'] = state.get('current_iteration', 0) + 1
    
    return state
