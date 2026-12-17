@echo off
setlocal
cd /d "%~dp0"
set "REPO_ROOT=%~dp0..\.."
set "PYTHONPATH=%REPO_ROOT%;%PYTHONPATH%"
python "%~dp0_BACKSIDE\SCRIPTS\run_packet.py" --input "%~dp0INPUT" --output "%~dp0OUTPUT"
set "EXIT_CODE=%ERRORLEVEL%"
echo.
echo BrainHandoff inbox run finished with exit code %EXIT_CODE%.
pause
exit /b %EXIT_CODE%
