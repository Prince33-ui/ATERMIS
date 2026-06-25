"""
main.py — smoke-test / CLI demo for the chatbot engine.

Run:
    python main.py
    python main.py --model medgemma:27b
"""

import argparse

from chatbot_engine import ChatbotEngine


def main():
    parser = argparse.ArgumentParser(description="Medical Chatbot CLI demo")
    parser.add_argument("--model", default="medgemma", help="Ollama model name")
    args = parser.parse_args()

    engine = ChatbotEngine(model_name=args.model)
    engine.load()

    print("Engine loaded. Type your question (or 'quit' to exit).\n")
    while True:
        query = input("You: ").strip()
        if not query:
            continue
        if query.lower() in ("quit", "exit", "q"):
            break

        response = engine.chat(query)
        print(f"\nAnswer: {response.answer}")
        if response.sources:
            print("Sources:")
            for src in response.sources:
                print(f"  [{src.source}] {src.disease} — {src.content[:80]}...")
        print()


if __name__ == "__main__":
    main()
