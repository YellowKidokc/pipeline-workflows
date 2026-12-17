@echo off
setlocal
set "REPO_ROOT=%~dp0..\.."
set "PYTHONPATH=%REPO_ROOT%;%PYTHONPATH%"
cd /d "%~dp0"
call "%~dp0_BACKSIDE\RUN_PIPELINE.bat" "%~dp0INPUT"
set "EXIT_CODE=%ERRORLEVEL%"
echo Inbox run finished with exit code %EXIT_CODE%.
pause
exit /b %EXIT_CODE%
