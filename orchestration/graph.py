from langgraph.graph import StateGraph, END
from orchestration.state import AgentState
from agents.planner import planner_node
from agents.researcher import search_node
from agents.summarizer import summarize_node
from agents.critic import critic_node
from agents.memory_node import memory_node
from config import Config

def should_continue(state: AgentState):
    """
    Conditional edge to decide if we need more iterations.
    """
    critique = state.get('self_critique', '')
    iteration = state.get('current_iteration', 0)
    
    # Parse score from critique (simple heuristic)
    score = 0
    if "Completeness Score:" in critique:
        try:
            score_line = [l for l in critique.split('\n') if "Completeness Score:" in l][0]
            score = int(score_line.split(':')[-1].strip().split('/')[0])
        except:
            score = 0
            
    # Max iterations safety
    if iteration >= Config.MAX_ITERATIONS:
        print(f"Reached max iterations ({Config.MAX_ITERATIONS}). Ending.")
        return "end"
    
    if score < Config.MIN_COMPLETENESS_SCORE:
        print(f"Score {score} < {Config.MIN_COMPLETENESS_SCORE}. Revising...")
        return "continue"
    
    print(f"Score {score} is sufficient. Ending.")
    return "end"

def create_research_graph():
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("searcher", search_node)
    workflow.add_node("summarizer", summarize_node)
    workflow.add_node("memory", memory_node)
    workflow.add_node("critic", critic_node)

    # Define edges
    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "searcher")
    workflow.add_edge("searcher", "summarizer")
    workflow.add_edge("summarizer", "memory")
    workflow.add_edge("memory", "critic")

    # Conditional edge
    workflow.add_conditional_edges(
        "critic",
        should_continue,
        {
            "continue": "summarizer",
            "end": END
        }
    )

    return workflow.compile()
