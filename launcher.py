#!/usr/bin/env python
"""
Simple launcher script for Streamlit app
"""
import subprocess
import sys

if __name__ == "__main__":
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], cwd="c:/project")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
