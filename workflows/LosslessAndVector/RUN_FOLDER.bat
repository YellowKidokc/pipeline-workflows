@echo off
setlocal
cd /d "%~dp0"
if "%~1"=="" (
  echo Usage: RUN_FOLDER.bat "source-folder" ["output-folder"]
  pause
  exit /b 2
)
set "REPO_ROOT=%~dp0..\.."
set "PYTHONPATH=%REPO_ROOT%;%PYTHONPATH%"
set "OUTPUT_DIR=%~2"
if "%OUTPUT_DIR%"=="" set "OUTPUT_DIR=%~dp0OUTPUT"
python "%~dp0_BACKSIDE\SCRIPTS\run_packet.py" --input "%~1" --output "%OUTPUT_DIR%"
set "EXIT_CODE=%ERRORLEVEL%"
echo.
echo BrainHandoff folder run finished with exit code %EXIT_CODE%.
pause
exit /b %EXIT_CODE%
