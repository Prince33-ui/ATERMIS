$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "Medical Healthcare Chatbot" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

$projectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$venvPython = Join-Path $projectDir ".venv\Scripts\python.exe"

if (Test-Path $venvPython) {
    $python = $venvPython
    Write-Host "Using project virtualenv: $python" -ForegroundColor Green
} else {
    $python = "python"
    Write-Host "Project virtualenv not found; using python from PATH" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Running environment check..." -ForegroundColor Yellow
& $python (Join-Path $projectDir "check_env.py")
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Environment check failed. Fix the FAIL items above, then rerun this script." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit $LASTEXITCODE
}

Write-Host ""
Write-Host "Starting Streamlit at http://localhost:8501" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server." -ForegroundColor Yellow
Write-Host ""

& $python -m streamlit run (Join-Path $projectDir "app.py")
