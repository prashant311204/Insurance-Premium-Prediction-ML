@echo off
setlocal
cd /d "%~dp0"

rem Prefer the per-user Python install used by this project; fall back to PATH.
set "PYTHON_CMD=python"
if exist "%LOCALAPPDATA%\Python\pythoncore-3.11-64\python.exe" set "PYTHON_CMD=%LOCALAPPDATA%\Python\pythoncore-3.11-64\python.exe"

set "API_PORT=8001"
set "FRONTEND_PORT=8501"
set "API_URL=http://127.0.0.1:%API_PORT%"

"%PYTHON_CMD%" -c "import fastapi, pandas, requests, sklearn, streamlit, uvicorn" >nul 2>&1
if errorlevel 1 (
    echo Project dependencies are missing. Install them with:
    echo   "%PYTHON_CMD%" -m pip install -r requirements.txt
    pause
    exit /b 1
)

if not exist "artifacts\model.pkl" (
    echo Model file not found: artifacts\model.pkl
    echo Train the model with: python -m src.pipeline.training_pipeline
    pause
    exit /b 1
)

"%PYTHON_CMD%" -c "import socket; s=socket.socket(); s.bind(('127.0.0.1', %API_PORT%)); s.close()" >nul 2>&1
if errorlevel 1 (
    echo Port %API_PORT% is already in use or unavailable. Stop its current process and try again.
    pause
    exit /b 1
)

"%PYTHON_CMD%" -c "import socket; s=socket.socket(); s.bind(('127.0.0.1', %FRONTEND_PORT%)); s.close()" >nul 2>&1
if errorlevel 1 (
    echo Port %FRONTEND_PORT% is already in use or unavailable. Stop its current process and try again.
    pause
    exit /b 1
)

start "Insurance Premium API" cmd /k ""%PYTHON_CMD%" -m uvicorn app:app --host 127.0.0.1 --port %API_PORT%"
start "Insurance Premium Frontend" cmd /k ""%PYTHON_CMD%" -m streamlit run Frontend.py --server.address 127.0.0.1 --server.port %FRONTEND_PORT%"
echo Started the API and Streamlit frontend.
echo API:      http://127.0.0.1:%API_PORT%/docs
echo Frontend: http://127.0.0.1:%FRONTEND_PORT%
endlocal
