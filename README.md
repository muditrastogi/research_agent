<<<<<<< HEAD
# 🤖 Autonomous Research & Report Agent

A high-performance, autonomous research platform powered by **LangGraph**, **Google Gemini 3**, and **Tavily**. This agentic system performs multi-step research, evaluates its own work, and persists knowledge in a local vector database.

---

## 🏗️ Architecture Overview

The system is built on a **cyclic directed acyclic graph (DAG)** using LangGraph, which allows the agent to loop back and refine its research if the initial results are insufficient.

### The Agentic Workflow
1.  **Strategic Planner**: Analyzes the user query and decomposes it into a structured research plan with specific sub-questions.
2.  **Autonomous Searcher**: Executes targeted web searches using the Tavily API to gather real-time data.
3.  **Synthesis Summarizer**: Integrates search results with historical research (from ChromaDB) to generate a comprehensive markdown report.
4.  **Persistent Memory**: Commits every report draft to **ChromaDB** using high-dimensional embeddings.
5.  **Self-Correction Critic**: Evaluates the report's completeness and depth. If the quality score is below the threshold, it triggers a **revision loop** back to the Summarizer/Searcher.

```mermaid
graph TD
    Start((Start)) --> Planner[Planner Node]
    Planner --> Searcher[Searcher Node]
    Searcher --> Summarizer[Summarizer Node]
    Summarizer --> Memory[Memory Writer]
    Memory --> Critic[Self-Critic Node]
    Critic -- Score < 8 --> Summarizer
    Critic -- Score >= 8 --> End((End))
```

---

## 🌟 Key Features

-   **Native Gemini 3 Integration**: Uses the latest `google-genai` SDK for state-of-the-art reasoning with `gemini-3-flash-preview`.
-   **Advanced Embeddings**: Leverages `gemini-embedding-001` (or `text-embedding-004`) for high-precision vector search.
-   **Self-Refinement Loop**: The agent isn't satisfied with the first draft; it critiques and improves its own output autonomously.
-   **RAG (Retrieval Augmented Generation)**: Every research step queries previous session memory to ensure context continuity.
-   **Modern Dashboard**: A sleek, dark-mode Bootstrap 5 UI for monitoring research progress in real-time.

---

## 📁 Project Structure

```text
research_agent/
├── app.py                  # Flask Web Server & API
├── config.py               # Centralized Configuration (Models, Keys)
├── list_models.py          # Diagnostic tool for Gemini SDK models
├── test_emb.py             # Diagnostic tool for Embedding generation
│
├── agents/                 # Individual Agent Logic
│   ├── planner.py          # Decomposes queries into plans
│   ├── researcher.py       # Handles external tool execution (Search)
│   ├── summarizer.py       # Narrative synthesis agent
│   ├── memory_node.py      # Persistence layer agent
│   └── critic.py           # Quality assurance agent
│
├── memory/                 # Vector Store implementation
│   └── chroma_store.py     # ChromaDB & Google GenAI Embeddings
│
├── orchestration/          # LangGraph Workflow Logic
│   ├── graph.py            # Graph definition and control flow
│   └── state.py            # Shared Agent State schema
│
└── static/templates/       # Web Frontend
```

---

## 🚀 Setup & Installation

### 1. Requirements
Ensure you have Python 3.10+ and a virtual environment active.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Configuration
Create a `.env` file from the example:
```bash
cp .env.example .env
```
Fill in your credentials:
-   `GEMINI_API_KEY`: From [Google AI Studio](https://aistudio.google.com/).
-   `TAVILY_API_KEY`: From [Tavily AI](https://tavily.com/).

### 4. Run Diagnostic Checks (Recommended)
Verify your Gemini SDK and models are accessible:
```bash
python list_models.py
python test_emb.py
```

### 5. Launch the Platform
```bash
python app.py
```
Visit `http://localhost:5000` to start researching.

---

## 🧪 Agentic Reasoning Logic

The "Brain" of this platform is the `Critic` node. It uses few-shot prompting to evaluate the `Summarizer` output:
-   **Completeness**: Does it cover all sub-questions from the plan?
-   **Depth**: Is the information granular or superficial?
-   **Action**: If "Revision Required" is `true`, the graph re-enters the refinement stage.

---

## 🛠 Tech Stack
-   **Orchestration**: LangGraph
-   **LLM**: Google Gemini 3 Flash Preview (`v1beta`)
-   **Embeddings**: Google GenAI Embedding v1
-   **Search**: Tavily Search API
-   **Database**: ChromaDB (Persistent)
-   **Backend**: Flask (Python 3.12+)
=======
# research_agent
Autonomous Research &amp; Report Agent
>>>>>>> 3d830039111e068119bbd13440658a732d3bc30b
