# CrewAI Multi-Agent Content Generator

A multi-agent **CrewAI** project with a **Streamlit** UI that researches a topic on the web and generates a polished markdown article using **Groq** LLMs.

## Workflow

1. **Planner Agent** (`agents/planner_agent.py`) — uses the DuckDuckGo **Web Search** tool (`tools/web_search.py`) to research the topic and create a structured outline.
2. **Writer Agent** (`agents/writer_agent.py`) — turns the research and outline into a full draft article.
3. **Editor Agent** (`agents/editor_agent.py`) — reviews, refines, and formats the **final markdown output**.

Shared writing rules live in `skills/content_guidelines.md` and are automatically loaded into the tasks.

## Folder Structure

```text
crew_ai/
├── agents/
│   ├── __init__.py
│   ├── planner_agent.py      # Content Planner (with Web Search tool)
│   ├── writer_agent.py       # Content Writer
│   └── editor_agent.py       # Content Editor
├── tasks/
│   ├── __init__.py
│   └── content_tasks.py      # planner_task, writer_task, editor_task
├── tools/
│   ├── __init__.py
│   └── web_search.py         # Free DuckDuckGo search tool (ddgs)
├── skills/
│   ├── __init__.py           # load_skill() helper
│   └── content_guidelines.md # Shared instructions for the tasks
├── crew_pipeline.py          # Connects agents, tasks, Groq LLM, and Crew
├── app.py                    # Streamlit web interface
├── pyproject.toml            # Project dependencies (managed by uv)
├── .env                      # Your Groq API key (do not commit)
└── README.md
```

## Prerequisites

- **Python 3.12** (CrewAI requires Python `>=3.10` and `<3.14` — Python `3.15` is not supported)
- **`uv`** package manager
- A **Groq API key** from https://console.groq.com/

## Setup (Windows PowerShell)

### 1. Install `uv` (if not already installed)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen your terminal, then verify:

```powershell
uv --version
```

### 2. Install Official Python 3.12

> **Note:** On Windows with Application Control / Smart App Control enabled, `uv`-downloaded (unsigned) Python binaries may be blocked with `os error 4551`. Installing official signed Python 3.12 avoids this issue.

```powershell
winget install Python.Python.3.12
```

*(Alternatively, download the Python 3.12 installer from https://www.python.org/downloads/windows/.)*

Close and reopen your terminal after installing Python 3.12.

### 3. Create `.venv` and Install Dependencies

If you currently have an old `.venv` active, deactivate it first:

```powershell
deactivate
```

Then create the virtual environment using your system-installed Python 3.12 and sync dependencies:

```powershell
uv venv --python 3.12 --clear --no-managed-python
uv sync --no-managed-python
```

### 4. Configure `.env`

Create or update `.env` in the project root with your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

*(The app automatically checks both `GROQ_API_KEY` and `GROQ_APIKEY`. You can also paste your key temporarily in the Streamlit sidebar.)*

No API key is required for web search — `tools/web_search.py` uses DuckDuckGo (`ddgs`).

## Run the App

```powershell
uv run --no-managed-python streamlit run app.py
```

Open the local URL printed by Streamlit (usually `http://localhost:8501`), then:

1. Select a Groq model in the sidebar (default: `groq/openai/gpt-oss-120b`) or enter a custom `groq/...` model name.
2. Adjust the temperature slider if needed.
3. Enter a topic (e.g. `Latest trends in AI Agents for 2026`).
4. Click **Generate Content**.
5. Expand **Planner** and **Writer** outputs if you want to inspect the intermediate steps, read the **Final Output (Editor Agent)**, and download it as `.md`.

## Customizing the Project

- **Change agent behavior:** edit files in `agents/` (`planner_agent.py`, `writer_agent.py`, `editor_agent.py`).
- **Change task prompts / outputs:** edit `tasks/content_tasks.py`.
- **Add or replace tools:** add a new `@tool` module in `tools/`, export it in `tools/__init__.py`, and attach it to an agent's `tools=[...]` list.
- **Edit shared writing guidelines:** update `skills/content_guidelines.md` (or add more `.md` files and load them with `load_skill("filename")`).

## Troubleshooting

| Issue | Fix |
| --- | --- |
| `uv : The term 'uv' is not recognized` | Install `uv` (Step 1), then close and reopen your terminal (or run `$env:Path = "$env:USERPROFILE\.local\bin;$env:Path"`). |
| `os error 4551: An Application Control policy has blocked this file` | Install official signed Python 3.12 (Step 2) and recreate `.venv` with `uv venv --python 3.12 --clear --no-managed-python` and `uv sync --no-managed-python`. |
| `unexpected argument '--clear'` on `uv sync` | Use `--clear` with `uv venv`, not `uv sync`. |
| Python 3.15 incompatibility | CrewAI requires `<3.14`. Use `--python 3.12` when creating `.venv`. |
| `Groq API key not found` | Add `GROQ_API_KEY=...` (or `GROQ_APIKEY=...`) to `.env`, or paste it into the Streamlit sidebar. |
| Model not found / rate limit error | Switch to `groq/openai/gpt-oss-20b` or `groq/qwen/qwen3.8-27b`, or enter another active Groq model ID in the sidebar's custom model field. |
