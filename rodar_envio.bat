@echo off
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
".venv\Scripts\python.exe" coletar.py >> envio.log 2>&1 #Busca as vagas, filtra e coloca no banco
".venv\Scripts\python.exe" enviar_novas.py >> envio.log 2>&1 #Envia e marca como enviada