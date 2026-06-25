import sys


def print_dependency_error(missing):
    print(f"Missing dependency: {missing}")
    print(f"Python being used: {sys.executable}")
    print("")
    print("Install dependencies:")
    print("  pip install -r requirements.txt")
    print("")
    print("Or with uv:")
    print("  uv sync")
