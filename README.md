# Multi-Agent System

A distributed multi-agent architecture where specialized agents (Research, Code, Database, and Summarization) run as independent servers and communicate through an Orchestrator coordinator using Agent-to-Agent (A2A) communication.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                  Orchestrator Agent                         │
│      (Main Coordinator - agents/orchestrator.py)            │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
│ Research Agent   │ │ Code Agent       │ │ Database Agent   │
│ (Port 9001)      │ │ (Port 9002)      │ │ (Port 9003)      │
└──────────────────┘ └──────────────────┘ └──────────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ Summarize Agent  │
                    │ (Port 9004)      │
                    └──────────────────┘
```

## Prerequisites

- Python 3.12 or higher
- `uv` package manager (lightweight, fast Python package manager)
- OpenAI API key

## Setup Instructions

### Step 1: Install `uv` Package Manager

`uv` is a fast, modern Python package manager. Install it on your system:

**On macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**On Windows (using PowerShell):**
```powershell
powershell -ExecutionPolicy BypassUser -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Verify installation:**
```bash
uv --version
```

### Step 2: Clone/Navigate to the Project

```bash
cd /path/to/multi-agent
```

### Step 3: Create Virtual Environment and Install Dependencies

`uv` automatically creates and manages a virtual environment. Just run:

```bash
uv sync
```

This command will:
- Create a `.venv` virtual environment
- Install all dependencies specified in `pyproject.toml`
- Lock dependencies to ensure reproducibility

### Step 4: Add New Dependencies (if needed)

If you need to add a new library:

```bash
uv add package-name
```

For example:
```bash
uv add requests
uv add pandas
```

This will automatically update `pyproject.toml` and the lock file.

### Step 5: Set Up Environment Variables

Create a `.env` file in the project root with your OpenAI API key:

```bash
cat > .env << EOF
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4
EOF
```

Replace `your-api-key-here` with your actual OpenAI API key.

## Running the System

### Important: Start Agents in Order

Each agent must be running as a server before the orchestrator can connect to them. Follow these steps in order:

### Terminal 1: Research Agent (Port 9001)

```bash
uv run python -m agents.research_agent
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:9001
```

### Terminal 2: Code Agent (Port 9002)

```bash
uv run python -m agents.code_agent
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:9002
```

### Terminal 3: Database Agent (Port 9003)

```bash
uv run python -m agents.db_agent
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:9003
```

### Terminal 4: Summarize Agent (Port 9004)

```bash
uv run python -m agents.summarize_agent
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:9004
```

### Terminal 5: Run the Orchestrator

Once all 4 agents are running and you see their server status messages, open a new terminal and run:
-m agents.orchestrator
```

The orchestrator will:
- Connect to all 4 agent servers via A2AClient
- Delegate tasks to Research, Code, and Database agents
- Route results to the Summarize agent for final synthesis
- Present aggregatedt servers
- Delegate tasks to appropriate agents
- Aggregate and present results

## Project Structure

```
multi-agent/
├── agents/
│   ├── __init__.py (Server on 9001)
│   ├── code_agent.py           # Expert in code generation & development (Server on 9002)
│   ├── db_agent.py             # Expert in databases & data management (Server on 9003)
│   ├── summarize_agent.py      # Expert in summarization (Server on 9004)
│   └── orchestrator.py         # Main coordinator (A2AClient connecting to all agents)
├── common/
│   ├── __init__.py
│   └── llm.py                  # LLM configuration (OpenAI)
├── main.py                     # Placeholder eLM configuration (OpenAI)
├── main.py                     # Entry point
├── pyproject.toml              # Project dependencies
├── README.md                   # This file
└── .env                        # Your environment variables (create this)
```

## Agent Descriptions

### Research Agent (Port 9001)
- Specializes in technical research, architecture design, and documentation analysis
- Provides system design recommendations
- Analyzes technical requirements

### Code Agent (Port 9002)
- Specializes in code generation and development
- Reviews and writes code
- Optimizes implementations

### Database Agent (Port 9003)
- Specializes in database design and data management
- Designs schemas and queries
- Manages data operations

### Summarize Agent (Port 9004)
- Specializes in summarization and information synthesis
- Condenses complex information
- Creates concise reports

## Communication Flow

1. **Initial Routing**: Orchestrator analyzes the task and routes it to appropriate agents (Research, Code, Database)
3. **Parallel Processing**: Research, Code, and Database agents (A2AServer) process their portions independently
4. **Responses**: All three agents return results to the orchestrator
5. **Summarization**: Orchestrator sends combined results to Summarize Agent for final synthesis
6. **Output**: Final summarized results presented to user
5. **Output**: Orchestrator aggregates and presents final results

## Troubleshooting

### Issue: "Failed to connect to agent"
- **Solution**: Ensure all 4 agents are running in separate terminals before starting the orchestrator
- Check that ports 9001-9004 are not blocked by firewall

### Issue: "OPENAI_API_KEY not found"
- **Solution**: Create a `.env` file with your OpenAI API key
- Run: `echo "OPENAI_API_KEY=your-key-here" > .env`

### Issue: "ModuleNotFoundError"
- **Solution**: Run `uv sync` to ensure all dependencies are installed
- Try: `uv run python -m pip list` to verify installations

### Issue: Port already in use
- **Solution**: Change the port in the agent file or kill the process using that port
- On macOS/Linux: `lsof -i :9001` (replace 9001 with the port number)

## Common Commands

```bash
# Sync dependencies
uv sync

# Add a new package
uv add package-name

# Remove a package
uv remove package-name

# Run a Python script
uv run python script.py

# Run a Python module
uv run python -m module.name

# List installed packages
uv pip list

# Update all dependencies
uv sync --upgrade
```

## API & LLM Configuration

The system uses OpenAI's GPT-4 model (configurable). The LLM is initialized in `common/llm.py`:

```python
from openai import OpenAI

openai_model = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
```

To change the model, update the `OPENAI_MODEL` environment variable in `.env`:

```
OPENAI_MODEL=gpt-3.5-turbo
```

## Performance Tips

1. **Run agents locally** for optimal latency
2. **Use appropriate models** based on task complexity (gpt-3.5-turbo is cheaper, gpt-4 is more capable)
3. **Monitor memory usage** with `uv run python -m memory_profiler script.py`

## Next Steps

1. Customize each agent's system prompt in their respective files
2. Add new agents by following the pattern in `agents/research_agent.py`
3. Extend the orchestrator with additional tools and capabilities
4. Connect to external APIs or databases as needed

## Support

For issues or questions about:
- **uv**: See https://docs.astral.sh/uv/
- **Strands Agents**: Check the agent framework documentation
- **OpenAI**: Visit https://platform.openai.com/docs/

---

**Happy agent orchestrating!** 🤖
