@echo off
setlocal EnableDelayedExpansion
title Theophysics Folder Snapshot ^& Statistics Matrix

rem ======================================================================
rem  Drag any folder onto this file, or double-click to choose a folder.
rem  Generates both:
rem    1. _FOLDER_SNAPSHOT.html (Directory tree, sizes, vocabulary pulse)
rem    2. _STATISTICS_MATRIX.html (Real 19-family analytics & CPEL scores)
rem    3. _INDEX.html (Dashboard linking both reports)
rem  Allows saving: Central output, In that folder, or Both!
rem ======================================================================

set "SCRIPT_DIR=%~dp0"
set "TARGET_FOLDER=%~1"

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Python is not found in your PATH.
    pause
    exit /b 1
)

if "%TARGET_FOLDER%"=="" (
    python "%SCRIPT_DIR%run_snapshot_and_matrix.py"
) else (
    python "%SCRIPT_DIR%run_snapshot_and_matrix.py" "%TARGET_FOLDER%"
)

if %errorlevel% neq 0 (
    echo.
    echo An error occurred during processing.
)

echo.
pause
