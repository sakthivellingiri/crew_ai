import os
from typing import Any

from crewai import Crew, LLM, Process, Task
from dotenv import load_dotenv

from agents import create_editor_agent, create_planner_agent, create_writer_agent
from tasks import create_editor_task, create_planner_task, create_writer_task

load_dotenv()

DEFAULT_GROQ_MODELS = [
    "groq/openai/gpt-oss-120b",
    "groq/openai/gpt-oss-20b",
    "groq/qwen/qwen3.8-27b",
]


def get_groq_api_key() -> str | None:
    """Read Groq API key from .env, supporting both GROQ_API_KEY and GROQ_APIKEY."""
    return os.getenv("GROQ_API_KEY") or os.getenv("GROQ_APIKEY")


def build_crew(
    topic: str,
    model: str = DEFAULT_GROQ_MODELS[0],
    temperature: float = 0.7,
    api_key: str | None = None,
) -> tuple[Crew, Task, Task, Task]:
    """Create the planner, writer, and editor agents, tasks, and sequential crew."""
    resolved_key = api_key or get_groq_api_key()
    if not resolved_key:
        raise ValueError(
            "Groq API key not found. Set GROQ_API_KEY (or GROQ_APIKEY) in .env "
            "or enter it in the sidebar."
        )

    # Ensure LiteLLM / Groq always sees the standard key name.
    os.environ["GROQ_API_KEY"] = resolved_key

    groq_llm = LLM(
        model=model,
        api_key=resolved_key,
        temperature=temperature,
    )

    planner_agent = create_planner_agent(topic=topic, llm=groq_llm)
    writer_agent = create_writer_agent(topic=topic, llm=groq_llm)
    editor_agent = create_editor_agent(topic=topic, llm=groq_llm)

    planner_task = create_planner_task(topic=topic, agent=planner_agent)
    writer_task = create_writer_task(
        topic=topic, agent=writer_agent, planner_task=planner_task
    )
    editor_task = create_editor_task(
        topic=topic,
        agent=editor_agent,
        planner_task=planner_task,
        writer_task=writer_task,
    )

    crew = Crew(
        agents=[planner_agent, writer_agent, editor_agent],
        tasks=[planner_task, writer_task, editor_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew, planner_task, writer_task, editor_task


def run_content_crew(
    topic: str,
    model: str = DEFAULT_GROQ_MODELS[0],
    temperature: float = 0.7,
    api_key: str | None = None,
) -> dict[str, Any]:
    """Run the 3-agent CrewAI pipeline and return outputs from each task."""
    crew, planner_task, writer_task, editor_task = build_crew(
        topic=topic,
        model=model,
        temperature=temperature,
        api_key=api_key,
    )
    final_result = crew.kickoff()

    return {
        "planner_output": planner_task.output.raw if planner_task.output else "",
        "writer_output": writer_task.output.raw if writer_task.output else "",
        "editor_output": editor_task.output.raw if editor_task.output else str(final_result),
    }
