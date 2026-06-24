import importlib
import json
import os
import shutil
import socket
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
FAISS_DIR = BASE_DIR / "faiss_index"
REQUIRED_DATA_FILES = [
    "dataset.csv",
    "symptom_Description.csv",
    "symptom_precaution.csv",
    "Symptom_severity.csv",
    "Training.csv",
    "Testing.csv",
]
REQUIRED_IMPORTS = {
    "streamlit": "streamlit",
    "langchain": "langchain",
    "langchain_community": "langchain-community",
    "langchain_core": "langchain-core",
    "faiss": "faiss-cpu",
    "pandas": "pandas",
    "sentence_transformers": "sentence-transformers",
    "ollama": "ollama",
}


failures = []
warnings = []


def ok(message):
    print(f"OK   {message}")


def warn(message):
    warnings.append(message)
    print(f"WARN {message}")


def fail(message):
    failures.append(message)
    print(f"FAIL {message}")


def import_version(module_name):
    module = importlib.import_module(module_name)
    return getattr(module, "__version__", "installed")


def check_python():
    print(f"Python version: {sys.version}")
    print(f"Python executable: {sys.executable}")
    if sys.version_info < (3, 11):
        fail("Python 3.11+ is required by pyproject.toml")
    else:
        ok("Python version is compatible")


def check_imports():
    for module_name, package_name in REQUIRED_IMPORTS.items():
        try:
            version = import_version(module_name)
            ok(f"{package_name} import works ({version})")
        except ImportError as exc:
            fail(f"{package_name} is missing: {exc}")
        except Exception as exc:
            fail(f"{package_name} import failed: {exc}")


def check_files():
    if not DATA_DIR.exists():
        fail(f"Missing data directory: {DATA_DIR}")
    else:
        ok(f"Data directory exists: {DATA_DIR}")
        for filename in REQUIRED_DATA_FILES:
            path = DATA_DIR / filename
            if path.exists() and path.stat().st_size > 0:
                ok(f"Data file exists: {filename}")
            else:
                fail(f"Missing or empty data file: {path}")

    index_file = FAISS_DIR / "index.faiss"
    pickle_file = FAISS_DIR / "index.pkl"
    if index_file.exists() and pickle_file.exists():
        ok("FAISS index files exist")
    else:
        fail("FAISS index is missing; run: python ingest.py")


def check_environment_variables():
    ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434").strip()
    if not ollama_host.startswith(("http://", "https://")):
        fail("OLLAMA_HOST must start with http:// or https://")
    else:
        ok(f"OLLAMA_HOST resolved to {ollama_host}")

    streamlit_port = os.getenv("STREAMLIT_SERVER_PORT")
    if streamlit_port:
        try:
            port = int(streamlit_port)
            if 1 <= port <= 65535:
                ok(f"STREAMLIT_SERVER_PORT is valid ({port})")
            else:
                fail("STREAMLIT_SERVER_PORT must be between 1 and 65535")
        except ValueError:
            fail("STREAMLIT_SERVER_PORT must be an integer")
    else:
        ok("STREAMLIT_SERVER_PORT is not set; Streamlit config/default will be used")

    for var_name in ("HF_HOME", "SENTENCE_TRANSFORMERS_HOME"):
        value = os.getenv(var_name)
        if not value:
            ok(f"{var_name} is not set; default cache location will be used")
            continue
        path = Path(value)
        if path.exists():
            ok(f"{var_name} points to an existing path: {path}")
        else:
            warn(f"{var_name} is set but the path does not exist yet: {path}")


def check_port(host="127.0.0.1", port=8501):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        if sock.connect_ex((host, port)) == 0:
            warn(f"Port {port} is already in use; Streamlit may already be running")
        else:
            ok(f"Port {port} is available")


def check_ollama():
    ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
    url = f"{ollama_host}/api/tags"
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        fail(f"Ollama is not reachable at {ollama_host}: {exc}")
        return
    except Exception as exc:
        fail(f"Ollama health check failed: {exc}")
        return

    models = payload.get("models", [])
    model_names = {model.get("name", "") for model in models}
    ok(f"Ollama is reachable at {ollama_host}")
    medgemma_models = sorted(
        name for name in model_names
        if name == "medgemma" or name.startswith("medgemma:")
    )
    if medgemma_models:
        ok(f"MedGemma model(s) available in Ollama: {', '.join(medgemma_models)}")
        if "medgemma:27b" not in medgemma_models:
            warn("MedGemma 27B is not installed; run: ollama pull medgemma:27b")
    else:
        fail("MedGemma model is missing; run: ollama pull medgemma")


def check_commands():
    python_path = shutil.which("python")
    if python_path:
        if Path(python_path).resolve() == Path(sys.executable).resolve():
            ok(f"Command found: python ({python_path})")
        else:
            try:
                result = subprocess.run(
                    ["python", "--version"],
                    capture_output=True,
                    text=True,
                    timeout=5,
                    check=False,
                )
                version = (result.stdout or result.stderr).strip()
            except Exception as exc:
                version = f"version check failed: {exc}"
            warn(
                "PATH python differs from this interpreter; launch with "
                f"{sys.executable} or activate .venv first. PATH python: {python_path} ({version})"
            )
    else:
        warn("Command not found on PATH: python")

    uv_path = shutil.which("uv")
    if uv_path:
        ok(f"Command found: uv ({uv_path})")
    else:
        warn("Command not found on PATH: uv")


def main():
    print("Environment preflight")
    print("=" * 40)
    check_python()
    check_imports()
    check_files()
    check_environment_variables()
    check_port()
    check_ollama()
    check_commands()

    print("=" * 40)
    if failures:
        print(f"Result: FAIL ({len(failures)} failure(s), {len(warnings)} warning(s))")
        return 1
    print(f"Result: OK ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
