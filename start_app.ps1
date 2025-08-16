# PDRM Social Analytics Dashboard Startup Script
Write-Host "Starting PDRM Social Analytics Dashboard..." -ForegroundColor Green

# Change to script directory
Set-Location $PSScriptRoot

# Check if virtual environment exists
if (Test-Path ".venv\Scripts\python.exe") {
    Write-Host "Virtual environment found. Starting Streamlit..." -ForegroundColor Yellow
    & .venv\Scripts\python.exe -m streamlit run app.py --server.port 5000
} else {
    Write-Host "Virtual environment not found. Please ensure .venv folder exists." -ForegroundColor Red
}

Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
