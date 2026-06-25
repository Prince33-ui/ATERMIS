"""
Interactive command-line chatbot powered by MedGemma + RAG.

Usage:
    .\\.venv\\Scripts\\python.exe chatbot.py
    .\\.venv\\Scripts\\python.exe chatbot.py --model medgemma:27b
"""

import argparse

from rag_pipeline import load_rag_chain


def run_chatbot(model_name="medgemma"):
    print("=" * 50)
    print("Healthcare Chatbot - MedGemma + RAG")
    print("=" * 50)
    print("Ask about symptoms, diseases, or precautions.")
    print("Type 'quit' to exit.\n")

    chain = load_rag_chain(model_name)
    print("\nReady! Ask your question.\n")

    while True:
        query = input("You: ").strip()

        if not query:
            continue
        if query.lower() in ("quit", "exit", "q"):
            print("Goodbye! Stay healthy.")
            break

        print("\nThinking...\n")
        result = chain.invoke({"query": query})

        print(f"MedGemma: {result['result']}")

        print("\nRetrieved from database:")
        for i, doc in enumerate(result["source_documents"], 1):
            src = doc.metadata.get("source", "unknown")
            disease = doc.metadata.get("disease", "")
            preview = doc.page_content[:90].replace("\n", " ")
            print(f"  {i}. [{src}] {disease} - {preview}...")

        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--model",
        default="medgemma",
        help="Ollama model name: 'medgemma' or 'medgemma:27b'",
    )
    args = parser.parse_args()
    run_chatbot(args.model)
