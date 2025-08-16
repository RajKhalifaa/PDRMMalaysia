@echo off
echo Starting PDRM Social Analytics Dashboard...
cd /d "%~dp0"
echo Virtual environment location: %~dp0.venv
.venv\Scripts\python.exe -m streamlit run app.py --server.port 5000
pause
