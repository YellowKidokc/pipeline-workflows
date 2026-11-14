@echo off
setlocal
if "%~1"=="" (
  echo Drag one paper, source, transcript, quote, or API Markdown file onto this launcher.
  pause
  exit /b 1
)
py -3 "%~dp0deep_classify_one.py" "%~1"
if errorlevel 1 pause

