from typing import List, Dict, TypedDict, Any, Optional

class AgentState(TypedDict):
    # Inputs
    user_query: str
    
    # Internal state
    plan: str
    search_results: List[Dict[str, Any]]
    summaries: List[str]
    memory_ids: List[str]
    current_iteration: int
    
    # Outputs
    final_report: str
    self_critique: str
    
    # Metadata
    metadata: Dict[str, Any] # tokens, latency, etc.
    
    # Control flow
    next_node: str
    finished: bool
