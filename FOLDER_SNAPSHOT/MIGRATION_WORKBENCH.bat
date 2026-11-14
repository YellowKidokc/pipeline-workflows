@echo off
setlocal
title Theophysics Migration Workbench
set "SOURCE=%~1"
if not defined SOURCE set "SOURCE=C:\Users\David\Documents\faiththruphysics.com"
python "%~dp0migration_workbench.py" "%SOURCE%"
if errorlevel 1 (
  echo.
  echo Migration Workbench stopped with an error.
  pause
)
endlocal
