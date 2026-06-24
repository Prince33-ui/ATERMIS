"""
rag_pipeline.py
---------------
Loads the FAISS index and wires up MedGemma (via Ollama)
as the LLM for answering questions.

RAG Flow:
  User query
    → embed with MiniLM
    → find top-K similar docs in FAISS
    → inject docs into MedGemma prompt
    → MedGemma generates grounded answer
"""

import os
import re
import json
import urllib.error
import urllib.request
from env_guard import print_dependency_error

try:
    from langchain_community.vectorstores import FAISS
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.llms import Ollama
    from langchain_core.prompts import PromptTemplate
    from langchain_core.runnables import RunnablePassthrough
    from langchain_core.output_parsers import StrOutputParser
except ModuleNotFoundError as exc:
    print_dependency_error(exc.name or "a required package")
    raise SystemExit(1) from exc

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAISS_INDEX_PATH = os.path.join(BASE_DIR, "faiss_index")
INSUFFICIENT_INFO_MESSAGE = "I don't have enough information. Please consult a doctor."
DISCLAIMER_MESSAGES = (
    "This is NOT a substitute for professional medical advice.",
    "This is not a substitute for professional medical advice.",
)
MISSING_DATA_TERMS = {
    "covid",
    "covid 19",
    "coronavirus",
    "sars cov 2",
}


def normalize_text(value):
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def clean_model_answer(answer):
    for disclaimer in DISCLAIMER_MESSAGES:
        answer = answer.replace(disclaimer, "").strip()
    if INSUFFICIENT_INFO_MESSAGE not in answer:
        return answer
    cleaned = answer.replace(INSUFFICIENT_INFO_MESSAGE, "").strip()
    return cleaned or answer


def missing_from_dataset_response(query):
    query_text = normalize_text(query)
    if any(term in query_text for term in MISSING_DATA_TERMS):
        return (
            "I could not find COVID-19/coronavirus in the local project CSV data. "
            "This dataset currently covers conditions such as Common Cold, Pneumonia, "
            "Dengue, Malaria, Diabetes, Typhoid, and others, but not COVID-19. "
            "Please consult a doctor for COVID-19 concerns."
        )
    return None


def format_final_answer(answer, query):
    cleaned = clean_model_answer(answer)
    if cleaned == INSUFFICIENT_INFO_MESSAGE:
        return (
            "I could not find enough relevant information in the local project CSV/FAISS database "
            "for that question. Please consult a doctor."
        )
    return cleaned


def extract_profile_section(text, label, next_labels):
    pattern = rf"{re.escape(label)}:\s*(.*?)(?=\s+(?:{'|'.join(re.escape(item) + ':' for item in next_labels)})|$)"
    match = re.search(pattern, text, flags=re.DOTALL)
    if not match:
        return ""
    return match.group(1).strip()


def split_csv_section(value):
    return [item.strip().rstrip(".") for item in value.split(",") if item.strip()]


def split_semicolon_section(value):
    return [item.strip().rstrip(".") for item in value.split(";") if item.strip()]


def split_sentences(value):
    return [item.strip() for item in re.split(r"(?<=[.!?])\s+(?=[A-Z])", value) if item.strip()]


def format_disease_profile(doc):
    text = doc.page_content
    labels = [
        "Disease",
        "Symptoms",
        "Severity summary",
        "Symptom severity weights",
        "Description",
        "Precautions",
    ]
    disease = doc.metadata.get("disease") or extract_profile_section(text, "Disease", labels)
    symptoms = split_csv_section(extract_profile_section(text, "Symptoms", labels))
    severity_summary = extract_profile_section(text, "Severity summary", labels)
    severity_weights = split_semicolon_section(
        extract_profile_section(text, "Symptom severity weights", labels)
    )
    description = extract_profile_section(text, "Description", labels)
    precautions = split_semicolon_section(extract_profile_section(text, "Precautions", labels))

    lines = [f"### {disease}"]
    if description:
        lines.extend(["", "**Description**", description])

    if symptoms:
        lines.extend(["", "**Symptoms**"])
        lines.extend(f"- {symptom}" for symptom in symptoms)

    if severity_summary or severity_weights:
        lines.extend(["", "**Severity**"])
        if severity_summary:
            for sentence in split_sentences(severity_summary):
                lines.append(f"- {sentence}")
        if severity_weights:
            lines.extend(["", "| Symptom | Severity |", "|---|---:|"])
            for item in severity_weights:
                if ":" in item:
                    symptom, weight = item.split(":", 1)
                    lines.append(f"| {symptom.strip()} | {weight.strip()} |")

    if precautions:
        lines.extend(["", "**Precautions**"])
        lines.extend(f"- {precaution}" for precaution in precautions)

    return "\n".join(lines)


def should_use_profile_format(query, docs):
    if not docs:
        return False
    first_doc = docs[0]
    if first_doc.metadata.get("source") != "disease_profile":
        return False
    disease = first_doc.metadata.get("disease", "")
    return bool(disease and normalize_text(disease) in normalize_text(query))


def get_ollama_models():
    host = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
    try:
        with urllib.request.urlopen(f"{host}/api/tags", timeout=5) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Ollama is not reachable at {host}. Start it with: ollama serve") from exc

    return sorted(
        model.get("name", "")
        for model in payload.get("models", [])
        if model.get("name")
    )


def resolve_ollama_model(model_name):
    installed_models = get_ollama_models()
    if model_name in installed_models:
        return model_name

    latest_name = f"{model_name}:latest"
    if ":" not in model_name and latest_name in installed_models:
        return latest_name

    raise RuntimeError(
        f"Ollama model '{model_name}' is not installed. "
        f"Installed models: {', '.join(installed_models) or 'none'}. "
        f"Install it with: ollama pull {model_name}"
    )


# ─────────────────────────────────────────────
# System Prompt for MedGemma
# ─────────────────────────────────────────────

PROMPT_TEMPLATE = """
You are MedGemma, a knowledgeable and empathetic medical AI assistant.
Your role is to help users understand symptoms, diseases, and precautions.

RULES:
- Answer ONLY using the provided context below.
- If the context contains the requested disease, symptoms, severity, description, or precautions, answer from that context.
- When available, include the relevant symptoms, severity summary/weights, and precautions.
- Say "I don't have enough information. Please consult a doctor." only when the context has no relevant information for the question.
- Be clear, concise, and compassionate in your responses.

Context (retrieved from medical database):
{context}

User Question: {question}

Answer:
"""


def load_rag_chain(model_name="medgemma"):
    """
    Builds and returns the full RAG chain using:
    - FAISS for vector retrieval
    - HuggingFace MiniLM for embeddings
    - MedGemma via Ollama as the LLM

    Args:
        model_name: Ollama model tag.
                    Use "medgemma" for 4B or "medgemma:27b" for 27B.
    """

    model_name = resolve_ollama_model(model_name)

    # ── Load Embeddings ───────────────────────
    # Must use the same model as in ingest.py!
    print("Loading embeddings model...")
    try:
        # Use model_kwargs to properly handle device placement and avoid meta tensor issues
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2",
            model_kwargs={
                "device": "cpu",  # Explicitly use CPU to avoid meta tensor issues
            },
            encode_kwargs={"normalize_embeddings": False}
        )
    except Exception as exc:
        raise RuntimeError(
            "Failed to load the embedding model 'all-MiniLM-L6-v2'. "
            "This is separate from Ollama/MedGemma. Try restarting the app, "
            "then run: .\\.venv\\Scripts\\python.exe ingest.py"
        ) from exc

    # ── Load FAISS Index ──────────────────────
    print("Loading FAISS vector index...")
    vectorstore = FAISS.load_local(
        FAISS_INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True  # safe — we built this index ourselves
    )

    # ── Retriever ─────────────────────────────
    # Fetches top 4 most relevant documents for each query
    def retrieve_documents(query, k=4):
        docs = vectorstore.similarity_search(query, k=8)
        profile_docs = [
            doc for doc in docs
            if doc.metadata.get("source") == "disease_profile"
        ]
        if profile_docs:
            query_text = normalize_text(query)
            top_disease = profile_docs[0].metadata.get("disease", "")
            disease_text = normalize_text(top_disease)
            if disease_text and disease_text in query_text:
                return [
                    doc for doc in profile_docs
                    if doc.metadata.get("disease") == top_disease
                ][:k]
            return profile_docs[:k]
        return docs[:k]

    class Retriever:
        def invoke(self, query):
            return retrieve_documents(query)

    retriever = Retriever()

    # ── MedGemma via Ollama ───────────────────
    print(f"Loading Ollama model: {model_name}...")
    llm = Ollama(
        model=model_name,
        temperature=0.1,      # low = more factual, less hallucination
        num_predict=512,      # max tokens to generate
    )

    # ── Prompt Template ───────────────────────
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )

    # ── Assemble RAG Chain using LCEL ────────────────────
    # Create the chain
    rag_chain = (
        RunnablePassthrough.assign(
            context=lambda x: "\n".join([
                doc.page_content for doc in retriever.invoke(x["query"])
            ]),
            question=lambda x: x["query"]  # Map query to question for prompt
        )
        | prompt
        | llm
        | StrOutputParser()
    )
    
    # Wrapper class to return both result and source documents
    class RAGChain:
        def __init__(self, chain, retriever):
            self.chain = chain
            self.retriever = retriever
        
        def invoke(self, input_dict):
            query = input_dict.get("query", "")
            if not query:
                return {
                    "result": "Please ask a question.",
                    "source_documents": []
                }
            
            docs = self.retriever.invoke(query)
            missing_response = missing_from_dataset_response(query)
            if missing_response:
                return {
                    "result": missing_response,
                    "source_documents": []
                }

            if should_use_profile_format(query, docs):
                return {
                    "result": format_disease_profile(docs[0]),
                    "source_documents": [docs[0]]
                }

            try:
                result = self.chain.invoke(input_dict)
                return {
                    "result": format_final_answer(result, query),
                    "source_documents": docs
                }
            except Exception as e:
                return {
                    "result": f"Error generating response: {str(e)}",
                    "source_documents": docs
                }
    
    return RAGChain(rag_chain, retriever)
