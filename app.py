from flask import Flask, render_template, request, jsonify
from orchestration.graph import create_research_graph
import time
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Initialize graph
graph = create_research_graph()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/research", methods=["POST"])
def research():
    data = request.json
    query = data.get("query")
    
    if not query:
        return jsonify({"error": "No query provided"}), 400

    print(f"\n>>> Starting research for: {query}")
    start_time = time.time()
    
    # Initialize state
    initial_state = {
        "user_query": query,
        "plan": "",
        "search_results": [],
        "summaries": [],
        "memory_ids": [],
        "current_iteration": 0,
        "final_report": "",
        "self_critique": "",
        "metadata": {},
        "next_node": "",
        "finished": False
    }
    
    try:
        final_state = graph.invoke(initial_state)
        
        execution_time = time.time() - start_time
        final_state['metadata']['total_latency'] = round(execution_time, 2)
        
        return jsonify(final_state)
    except Exception as e:
        print(f"Error during graph execution: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
