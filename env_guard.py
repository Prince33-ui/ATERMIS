import sys


def print_dependency_error(missing):
    print(f"Missing dependency: {missing}")
    print(f"Python being used: {sys.executable}")
    print("")
    print("Use the project virtualenv:")
    print(r"  .\.venv\Scripts\python.exe chatbot.py")
    print(r"  .\.venv\Scripts\python.exe -m streamlit run app.py")
    print("")
    print("Or activate it first:")
    print(r"  .\.venv\Scripts\Activate.ps1")
    print("  python chatbot.py")
