# LangGraph Agents

A hands-on repository documenting my journey learning **LangGraph** and building stateful AI agents with **LangChain** and **Google Gemini**.

## Project Structure

```text
LangGraph/
├── .gitignore
├── README.md
└── langgraph-chat/
    ├── .env.example        # Template for your Gemini API key
    ├── .gitignore
    ├── requirements.txt    # Python dependencies
    └── chat.py             # Minimal LangGraph chatbot using Gemini
```

## Current Implementation: `langgraph-chat`

`langgraph-chat/chat.py` demonstrates the core building blocks of a LangGraph application:

```mermaid
flowchart LR
    START([START]) --> chatbot[chatbot node\nGemini LLM]
    chatbot --> END([END])
```

### Key Concepts Covered
- **State (`TypedDict`)**: Defines the shared data schema (`messages`) passed between nodes in the graph.
- **Message Reducer (`add_messages`)**: Uses `Annotated[list, add_messages]` so new messages are appended to the conversation state rather than overwriting previous ones.
- **Nodes (`chatbot`)**: A Python function that reads the current `State`, calls `ChatGoogleGenerativeAI`, and returns the updated state fragment.
- **Graph Construction (`StateGraph`)**: Connects `START -> chatbot -> END` and compiles it into an executable graph with `graphbuilder.compile()`.
- **Invocation (`graph.invoke`)**: Runs the compiled graph with an initial user message and prints the resulting state.

## Tech Stack

- [LangGraph](https://github.com/langchain-ai/langgraph) — Stateful, graph-based agent orchestration
- [LangChain](https://github.com/langchain-ai/langchain) — LLM abstractions and integrations
- [langchain-google-genai](https://pypi.org/project/langchain-google-genai/) — Google Gemini chat model integration
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Local environment variable management

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/githarshil/Langgraph_agents.git
cd Langgraph_agents/langgraph-chat
```

### 2. Create a virtual environment and install dependencies
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Configure your Gemini API key
Copy `.env.example` to `.env` and add your key from [Google AI Studio](https://aistudio.google.com/apikey):

```powershell
Copy-Item .env.example .env
```

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4. Run the graph
```powershell
.\.venv\Scripts\python.exe chat.py
```

## Learning Roadmap

- [x] Basic `StateGraph` with a single Gemini LLM node
- [ ] Multi-turn conversation memory with `InMemorySaver` checkpointing
- [ ] Tool calling and conditional edges (ReAct agent loop)
- [ ] Human-in-the-loop interrupts and persistence
- [ ] Multi-agent workflows
