@echo off
setlocal
set "REPO_ROOT=%~dp0..\.."
set "PYTHONPATH=%REPO_ROOT%;%PYTHONPATH%"
cd /d "%~dp0"
if "%~1"=="" (
  echo Usage: RUN_FOLDER.bat "source-folder" ["output-folder"]
  pause
  exit /b 2
)
call "%~dp0_BACKSIDE\RUN_PIPELINE.bat" "%~1" "%~2"
set "EXIT_CODE=%ERRORLEVEL%"
echo Folder run finished with exit code %EXIT_CODE%.
pause
exit /b %EXIT_CODE%
