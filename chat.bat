@echo off
setlocal

set "PROJECT_DIR=%~dp0"
set "VENV_PYTHON=%PROJECT_DIR%.venv\Scripts\python.exe"

if not exist "%VENV_PYTHON%" (
    echo Project virtualenv not found. Run:
    echo   uv sync
    exit /b 1
)

"%VENV_PYTHON%" "%PROJECT_DIR%chatbot.py" %*
