@echo off
setlocal EnableExtensions
title Folder Research Intake

set "WORKFLOW_DIR=%~dp0"
set "LDR_PYTHON=D:\GitHub\local-deep-research\.venv\Scripts\python.exe"

if exist "%LDR_PYTHON%" (
    set "PYTHON_EXE=%LDR_PYTHON%"
) else (
    where py.exe >nul 2>&1
    if errorlevel 1 (
        set "PYTHON_EXE=python.exe"
    ) else (
        set "PYTHON_EXE=py.exe"
    )
)

"%PYTHON_EXE%" "%WORKFLOW_DIR%BACKSIDE\guided_workflow.py"
set "EXIT_CODE=%ERRORLEVEL%"
echo.
if "%EXIT_CODE%"=="0" (
    echo Workflow finished.
) else (
    echo Workflow stopped with exit code %EXIT_CODE%. Review the receipts and console message.
)
pause
exit /b %EXIT_CODE%
