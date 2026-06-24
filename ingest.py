"""
ingest.py - Fixed version matching your actual CSV structures
"""

import os
import sys

try:
    import pandas as pd
    from langchain_core.documents import Document
    from langchain_community.vectorstores import FAISS
    from langchain_community.embeddings import HuggingFaceEmbeddings
except ModuleNotFoundError as exc:
    missing = exc.name or "a required package"
    print(f"Missing dependency: {missing}")
    print(f"Python being used: {sys.executable}")
    print("")
    print("Run ingest with the project virtualenv:")
    print(r"  .\.venv\Scripts\python.exe ingest.py")
    print("")
    print("Or install dependencies into the current Python first:")
    print("  python -m pip install -r requirements.txt")
    raise SystemExit(1) from exc

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_dataset(path=None):
    """
    NO header row.
    Col 0 = Disease, Col 1-17 = Symptoms
    """
    if path is None:
        path = os.path.join(DATA_DIR, "dataset.csv")
    df = pd.read_csv(path, header=None)
    df.fillna("", inplace=True)
    docs = []
    for _, row in df.iterrows():
        disease = str(row[0]).strip()
        if not disease:
            continue
        symptoms = [str(row[i]).strip() for i in range(1, 18) if str(row[i]).strip()]
        text = f"Disease: {disease}. Symptoms: {', '.join(symptoms)}."
        docs.append(Document(
            page_content=text,
            metadata={"source": "dataset", "disease": disease}
        ))
    return docs


def load_descriptions(path=None):
    """
    Has header: Disease, Description (first row IS the header)
    """
    if path is None:
        path = os.path.join(DATA_DIR, "symptom_Description.csv")
    df = pd.read_csv(path, header=None)  # no header — first row is data
    df.fillna("", inplace=True)
    docs = []
    for _, row in df.iterrows():
        disease = str(row[0]).strip()
        if not disease:
            continue
        description = str(row[1]).strip()
        text = f"Medical description of {disease}: {description}"
        docs.append(Document(
            page_content=text,
            metadata={"source": "description", "disease": disease}
        ))
    return docs


def load_precautions(path=None):
    """
    Has header: Disease, Precaution_1, Precaution_2, Precaution_3, Precaution_4
    First row is data (no header)
    """
    if path is None:
        path = os.path.join(DATA_DIR, "symptom_precaution.csv")
    df = pd.read_csv(path, header=None)
    df.fillna("", inplace=True)
    docs = []
    for _, row in df.iterrows():
        disease = str(row[0]).strip()
        if not disease:
            continue
        precautions = [str(row[i]).strip() for i in range(1, 5) if str(row[i]).strip()]
        text = f"Precautions for {disease}: {'; '.join(precautions)}."
        docs.append(Document(
            page_content=text,
            metadata={"source": "precaution", "disease": disease}
        ))
    return docs


def load_severity(path=None):
    """
    Symptom, weight columns.
    Auto-detects the filename in data/ folder.
    """
    # Auto-find the severity file
    if path is None:
        for fname in os.listdir(DATA_DIR):
            if "severity" in fname.lower():
                path = os.path.join(DATA_DIR, fname)
                print(f"   Found severity file: {fname}")
                break
    if path is None:
        print("⚠️  Severity file not found, skipping...")
        return []

    df = pd.read_csv(path, header=None)
    df.fillna("", inplace=True)
    docs = []
    for _, row in df.iterrows():
        symptom = str(row[0]).strip()
        if not symptom:
            continue
        weight = str(row[1]).strip()
        text = f"Symptom '{symptom}' has a severity weight of {weight} out of 7."
        docs.append(Document(
            page_content=text,
            metadata={"source": "severity"}
        ))
    return docs


def clean_term(value):
    return str(value).strip().replace("_", " ").replace("  ", " ")


def add_symptoms_from_dataset(disease_symptoms):
    dataset_path = os.path.join(DATA_DIR, "dataset.csv")
    dataset = pd.read_csv(dataset_path, header=None).fillna("")
    for _, row in dataset.iterrows():
        disease = clean_term(row[0])
        if not disease:
            continue
        symptoms = disease_symptoms.setdefault(disease, set())
        for value in row[1:18]:
            symptom = clean_term(value)
            if symptom:
                symptoms.add(symptom)


def add_symptoms_from_matrix(disease_symptoms, filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return

    df = pd.read_csv(path).fillna(0)
    if "prognosis" not in df.columns:
        return

    symptom_columns = [column for column in df.columns if column != "prognosis"]
    for _, row in df.iterrows():
        disease = clean_term(row["prognosis"])
        if not disease:
            continue
        symptoms = disease_symptoms.setdefault(disease, set())
        for column in symptom_columns:
            try:
                present = int(row[column]) == 1
            except (TypeError, ValueError):
                present = str(row[column]).strip() == "1"
            if present:
                symptoms.add(clean_term(column))


def load_severity_map():
    severity_path = None
    for fname in os.listdir(DATA_DIR):
        if "severity" in fname.lower() and fname.lower().endswith(".csv"):
            severity_path = os.path.join(DATA_DIR, fname)
            break
    if severity_path is None:
        return {}

    severity_df = pd.read_csv(severity_path, header=None).fillna("")
    severity = {}
    for _, row in severity_df.iterrows():
        symptom = clean_term(row[0])
        if not symptom:
            continue
        try:
            severity[symptom] = int(row[1])
        except (TypeError, ValueError):
            severity[symptom] = str(row[1]).strip()
    return severity


def summarize_severity(symptoms, severity_map):
    values = []
    details = []
    for symptom in symptoms:
        weight = severity_map.get(symptom)
        if weight in (None, ""):
            continue
        details.append(f"{symptom}: {weight}/7")
        if isinstance(weight, int):
            values.append(weight)

    if not details:
        return "", ""

    if values:
        max_weight = max(values)
        average = sum(values) / len(values)
        summary = f"Average symptom severity: {average:.1f}/7. Highest symptom severity: {max_weight}/7."
    else:
        summary = ""
    return summary, "; ".join(details)


def build_disease_profiles():
    descriptions_path = os.path.join(DATA_DIR, "symptom_Description.csv")
    precautions_path = os.path.join(DATA_DIR, "symptom_precaution.csv")

    disease_symptoms = {}
    add_symptoms_from_dataset(disease_symptoms)
    add_symptoms_from_matrix(disease_symptoms, "Training.csv")
    add_symptoms_from_matrix(disease_symptoms, "Testing.csv")
    severity_map = load_severity_map()

    descriptions = {}
    desc_df = pd.read_csv(descriptions_path, header=None).fillna("")
    for _, row in desc_df.iterrows():
        disease = clean_term(row[0])
        if disease:
            descriptions[disease] = str(row[1]).strip()

    precautions = {}
    prec_df = pd.read_csv(precautions_path, header=None).fillna("")
    for _, row in prec_df.iterrows():
        disease = clean_term(row[0])
        if not disease:
            continue
        values = [clean_term(value) for value in row[1:5]]
        precautions[disease] = [value for value in values if value]

    docs = []
    for disease in sorted(disease_symptoms):
        symptoms = sorted(disease_symptoms[disease])
        description = descriptions.get(disease, "")
        disease_precautions = precautions.get(disease, [])
        severity_summary, severity_details = summarize_severity(symptoms, severity_map)
        text_parts = [
            f"Disease: {disease}.",
            f"Symptoms: {', '.join(symptoms)}.",
        ]
        if severity_summary:
            text_parts.append(f"Severity summary: {severity_summary}")
        if severity_details:
            text_parts.append(f"Symptom severity weights: {severity_details}.")
        if description:
            text_parts.append(f"Description: {description}")
        if disease_precautions:
            text_parts.append(f"Precautions: {'; '.join(disease_precautions)}.")
        docs.append(Document(
            page_content=" ".join(text_parts),
            metadata={"source": "disease_profile", "disease": disease}
        ))
    return docs


def build_index():
    print("Loading CSV files...")
    all_docs = (
        build_disease_profiles() +
        load_severity()
    )
    print(f"Total documents loaded: {len(all_docs)}")

    print("\nGenerating embeddings (first time may download ~90MB model)...")
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2",
        model_kwargs={
            "device": "cpu",  # Explicitly use CPU to avoid meta tensor issues
        },
        encode_kwargs={"normalize_embeddings": False}
    )

    print("\nBuilding FAISS vector index...")
    vectorstore = FAISS.from_documents(all_docs, embeddings)
    vectorstore.save_local(os.path.join(BASE_DIR, "faiss_index"))
    print("Index saved to ./faiss_index/")
    print("\nIngest complete!")


if __name__ == "__main__":
    build_index()
