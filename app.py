"""
Streamlit frontend for Medical Healthcare Chatbot (MedGemma + RAG).
"""

import json
from datetime import datetime
from pathlib import Path

from env_guard import print_dependency_error

try:
    import streamlit as st
except ModuleNotFoundError as exc:
    print_dependency_error(exc.name or "streamlit")
    raise SystemExit(1) from exc

from rag_pipeline import get_ollama_models, load_rag_chain


BASE_DIR = Path(__file__).resolve().parent
CHAT_HISTORY_PATH = BASE_DIR / "chat_history.json"


def load_chat_history():
    if not CHAT_HISTORY_PATH.exists():
        return []
    try:
        return json.loads(CHAT_HISTORY_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []


def serialize_sources(sources):
    serialized = []
    for source in sources:
        if isinstance(source, dict):
            serialized.append(source)
            continue
        serialized.append({
            "source": source.metadata.get("source", "unknown"),
            "disease": source.metadata.get("disease", ""),
            "content": source.page_content,
        })
    return serialized


def save_chat_history(messages):
    serializable = []
    for message in messages:
        item = {
            "role": message.get("role", ""),
            "content": message.get("content", ""),
        }
        if "sources" in message:
            item["sources"] = serialize_sources(message.get("sources", []))
        serializable.append(item)
    CHAT_HISTORY_PATH.write_text(json.dumps(serializable, indent=2), encoding="utf-8")


def get_source_fields(source):
    if isinstance(source, dict):
        return (
            source.get("source", "unknown"),
            source.get("disease", ""),
            source.get("content", ""),
        )
    return (
        source.metadata.get("source", "unknown"),
        source.metadata.get("disease", ""),
        source.page_content,
    )


def render_sources(sources):
    if not sources:
        return
    with st.expander("Retrieved Sources", expanded=False):
        for i, source in enumerate(sources, 1):
            src, disease, content = get_source_fields(source)
            preview = content[:220].replace("\n", " ")
            st.markdown(f"**{i}. [{src}]** *{disease}*")
            st.caption(preview + "...")


def get_medgemma_options():
    try:
        models = [
            model for model in get_ollama_models()
            if model == "medgemma" or model.startswith("medgemma:")
        ]
    except Exception as exc:
        st.sidebar.error(str(exc))
        models = []
    return models or ["medgemma"]


st.set_page_config(
    page_title="Medical Chatbot",
    page_icon="health",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "messages" not in st.session_state:
    st.session_state.messages = load_chat_history()

if "chain" not in st.session_state:
    st.session_state.chain = None
    st.session_state.current_model = None
    st.session_state.model_loaded = False

with st.sidebar:
    st.title("Settings")

    model_options = get_medgemma_options()
    model_choice = st.selectbox(
        "Select MedGemma Model",
        model_options,
        help="Only locally installed Ollama models are shown.",
    )
    if "medgemma:27b" not in model_options:
        st.caption("27B is not installed. Run: ollama pull medgemma:27b")

    previous_questions = [
        message["content"]
        for message in st.session_state.messages
        if message.get("role") == "user"
    ]
    if previous_questions:
        st.divider()
        st.markdown("### Previous Questions")
        for question in previous_questions[-8:]:
            st.caption(question)

    st.divider()
    st.markdown("""
    ### About
    This assistant uses:
    - MedGemma through Ollama
    - FAISS vector search
    - Local CSV data from the project `data/` folder

    ### Disclaimer
    This tool is for informational purposes only and is not a substitute for professional medical advice.
    """)

st.title("Healthcare Chatbot")
st.markdown("*Ask about symptoms, severity, precautions, or disease descriptions.*")
st.divider()

if not st.session_state.model_loaded or st.session_state.current_model != model_choice:
    with st.spinner(f"Loading {model_choice}..."):
        try:
            st.session_state.chain = load_rag_chain(model_choice)
            st.session_state.current_model = model_choice
            st.session_state.model_loaded = True
            st.success(f"Model {model_choice} loaded successfully.")
        except Exception as exc:
            st.session_state.chain = None
            st.session_state.model_loaded = False
            st.error(f"Error loading model: {exc}")
            st.info("If Ollama is offline, run: ollama serve. If a model is missing, run: ollama pull <model-name>.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            render_sources(message.get("sources", []))

if st.session_state.chain is None:
    st.warning("Model not yet loaded.")
    if st.button("Retry Loading Model"):
        st.rerun()
else:
    user_input = st.chat_input("Ask about symptoms, severity, precautions, or disease descriptions...")
    if user_input:
        user_message = {"role": "user", "content": user_input}
        st.session_state.messages.append(user_message)
        save_chat_history(st.session_state.messages)

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    result = st.session_state.chain.invoke({"query": user_input})
                    response_text = result["result"]
                    source_documents = serialize_sources(result.get("source_documents", []))

                    st.markdown(response_text)
                    render_sources(source_documents)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response_text,
                        "sources": source_documents,
                    })
                    save_chat_history(st.session_state.messages)
                except Exception as exc:
                    st.error(f"Error: {exc}")
                    st.info("If this mentions a missing model, install it with: ollama pull <model-name>.")

st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("Clear History", use_container_width=True):
        st.session_state.messages = []
        if CHAT_HISTORY_PATH.exists():
            CHAT_HISTORY_PATH.unlink()
        st.rerun()
with col2:
    if st.button("Example Questions", use_container_width=True):
        st.info("""
        Try asking:
        - common cold symptoms severity and precautions
        - What are the symptoms of diabetes?
        - Tell me about hypertension precautions
        - I have headache and fever
        """)
with col3:
    st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
