@echo off
setlocal
py -3 "%~dp0paper_dossier_intelligence.py" >> "%~dp0daily-readout.log" 2>&1
exit /b %ERRORLEVEL%

