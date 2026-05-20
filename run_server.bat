@echo off
REM Inicia o servidor Flask (modo API-first: frontend oculto por padrão)
set SHOW_UI=false
python server.py
pause