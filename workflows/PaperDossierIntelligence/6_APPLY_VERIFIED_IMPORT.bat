@echo off
setlocal
echo This copies high-confidence files into dossier channels and retains every source.
choice /C YN /M "Apply the hash-verified copy plan"
if errorlevel 2 exit /b 0
py -3 "%~dp0stage_verified_copies.py" --apply
if errorlevel 1 pause

