import re

import streamlit as st

from crew_pipeline import DEFAULT_GROQ_MODELS, get_groq_api_key, run_content_crew

st.set_page_config(
    page_title="CrewAI Topic Generator",
    page_icon="🤖",
    layout="wide",
)

st.title("CrewAI Multi-Agent Content Generator")
st.caption(
    "Uses 3 sequential agents — **Planner (with Web Search)** → **Writer** → **Editor** — powered by **Groq**."
)

with st.sidebar:
    st.header("Configuration")

    env_key = get_groq_api_key()
    if env_key:
        st.success("Groq API key loaded from `.env`")
        sidebar_api_key = ""
    else:
        st.warning("No Groq API key found in `.env`")
        sidebar_api_key = st.text_input(
            "Groq API Key",
            type="password",
            help="Set GROQ_API_KEY or GROQ_APIKEY in .env, or paste it here for this session.",
        )

    model = st.selectbox(
        "Groq Model",
        options=DEFAULT_GROQ_MODELS,
        index=0,
    )
    custom_model = st.text_input(
        "Custom Model Override (optional)",
        placeholder="e.g. groq/openai/gpt-oss-20b",
    )
    selected_model = custom_model.strip() or model

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
    )

    show_intermediate = st.checkbox("Show Planner & Writer steps", value=True)

topic = st.text_input(
    "Enter a Topic",
    placeholder="e.g. Latest trends in AI Agents for 2026",
)

generate_clicked = st.button("Generate Content", type="primary", use_container_width=True)

if generate_clicked:
    cleaned_topic = topic.strip()
    active_key = sidebar_api_key.strip() or env_key

    if not cleaned_topic:
        st.error("Please enter a topic first.")
    elif not active_key:
        st.error("Please provide a Groq API key in `.env` or in the sidebar.")
    else:
        with st.status("Running CrewAI agents...", expanded=True) as status:
            st.write("1. **Planner Agent** is searching the web and building an outline...")
            st.write("2. **Writer Agent** is drafting the article...")
            st.write("3. **Editor Agent** is polishing the final output...")
            try:
                outputs = run_content_crew(
                    topic=cleaned_topic,
                    model=selected_model,
                    temperature=temperature,
                    api_key=active_key,
                )
                status.update(label="Done! All 3 agents finished.", state="complete", expanded=False)
                st.session_state["last_topic"] = cleaned_topic
                st.session_state["last_outputs"] = outputs
            except Exception as exc:
                status.update(label="Run failed", state="error", expanded=True)
                st.error(f"Error running CrewAI: {exc}")

if "last_outputs" in st.session_state:
    outputs = st.session_state["last_outputs"]
    last_topic = st.session_state.get("last_topic", "article")

    if show_intermediate:
        with st.expander("1. Planner Agent Output (Research & Outline)", expanded=False):
            st.markdown(outputs.get("planner_output", ""))

        with st.expander("2. Writer Agent Output (Draft)", expanded=False):
            st.markdown(outputs.get("writer_output", ""))

    st.subheader("Final Output (Editor Agent)")
    final_md = outputs.get("editor_output", "")
    st.markdown(final_md)

    safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", last_topic).strip("_") or "article"
    st.download_button(
        label="Download Final Output (.md)",
        data=final_md,
        file_name=f"{safe_name}.md",
        mime="text/markdown",
    )
