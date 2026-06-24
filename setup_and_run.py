#!/usr/bin/env python
"""
Setup and run the Streamlit app
"""
import subprocess
import sys
import os

def install_packages():
    """Install required packages"""
    packages = [
        "streamlit>=1.28.0",
        "langchain>=0.2.0",
        "langchain-community>=0.2.0",
        "pandas>=2.0.0",
        "ollama>=0.2.0",
        "faiss-cpu>=1.13.0",
        "sentence-transformers>=3.0.0"
    ]
    
    print("📦 Installing required packages...")
    for package in packages:
        print(f"  Installing {package}...")
        subprocess.run([sys.executable, "-m", "pip", "install", package, "--quiet"], check=False)
    print("✓ Installation complete!")

def run_app():
    """Run the Streamlit app"""
    print("\n🚀 Starting Streamlit app...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])

if __name__ == "__main__":
    os.chdir("c:/project")
    
    # First try to import streamlit, if it fails, install packages
    try:
        import streamlit
        print(f"✓ Streamlit {streamlit.__version__} already installed")
    except ImportError:
        install_packages()
    
    # Run the app
    run_app()
