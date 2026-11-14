@echo off
setlocal
py -3 "%~dp0paper_dossier_intelligence.py" --open
if errorlevel 1 pause

