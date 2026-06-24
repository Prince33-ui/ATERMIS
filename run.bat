@echo off
setlocal

set "PROJECT_DIR=%~dp0"
set "VENV_PYTHON=%PROJECT_DIR%.venv\Scripts\python.exe"

echo.
echo Medical Healthcare Chatbot
echo ========================================

if exist "%VENV_PYTHON%" (
    set "PYTHON_CMD=%VENV_PYTHON%"
    echo Using project virtualenv: %PYTHON_CMD%
) else (
    set "PYTHON_CMD=python"
    echo Project virtualenv not found; using python from PATH
)

echo.
echo Running environment check...
"%PYTHON_CMD%" "%PROJECT_DIR%check_env.py"
if errorlevel 1 (
    echo.
    echo Environment check failed. Fix the FAIL items above, then rerun this script.
    pause
    exit /b 1
)

echo.
echo Starting Streamlit at http://localhost:8501
echo Press Ctrl+C to stop the server.
echo.

"%PYTHON_CMD%" -m streamlit run "%PROJECT_DIR%app.py"

pause
