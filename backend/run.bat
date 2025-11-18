@echo off
cd /d c:\Project_help\Chrome_Extensions\predictive-tab-manager\backend
set PYTHONPATH=.
.venv\Scripts\uvicorn.exe app:app --host 127.0.0.1 --port 8000
pause
