@echo off
setlocal
if not exist "%~dp0PAPER_DOSSIER_INTELLIGENCE.html" (
  echo Build the dossier HTML first.
  pause
  exit /b 1
)
start "" "%~dp0PAPER_DOSSIER_INTELLIGENCE.html"

