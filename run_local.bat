@echo off
setlocal
cd /d "%~dp0"

python -c "import fastapi, pandas, requests, sklearn, streamlit, uvicorn" >nul 2>&1
if errorlevel 1 (
    echo Project dependencies are missing. Install them with:
    echo   python -m pip install -r requirements.txt
    pause
    exit /b 1
)

if not exist "artifacts\model.pkl" (
    echo Model file not found: artifacts\model.pkl
    echo Train the model with: python -m src.pipeline.training_pipeline
    pause
    exit /b 1
)

python -c "import socket; s=socket.socket(); s.bind(('127.0.0.1', 8000)); s.close()" >nul 2>&1
if errorlevel 1 (
    echo Port 8000 is already in use or unavailable. Stop its current process and try again.
    pause
    exit /b 1
)

python -c "import socket; s=socket.socket(); s.bind(('127.0.0.1', 8501)); s.close()" >nul 2>&1
if errorlevel 1 (
    echo Port 8501 is already in use or unavailable. Stop its current process and try again.
    pause
    exit /b 1
)

start "Insurance Premium API" cmd /k "python -m uvicorn app:app --host 127.0.0.1 --port 8000"
start "Insurance Premium Frontend" cmd /k "python -m streamlit run Frontend.py --server.address 127.0.0.1 --server.port 8501"
echo Started the API and Streamlit frontend.
echo API:      http://127.0.0.1:8000/docs
echo Frontend: http://127.0.0.1:8501
endlocal
