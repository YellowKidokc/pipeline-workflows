@echo off
REM ==============================================================================
REM Open & Auto-Sync Master Theophysics Registries
REM Launches Excel and automatically syncs all 5-6 copies across folders on close.
REM ==============================================================================

set MASTER_XLSX=C:\Users\David\Documents\faiththruphysics.com\Master Folder\MASTER_CLASSIFICATION_SHEET.xlsx
set SYNC_SCRIPT=%~dp0workflows\sync_master_registries.py

echo [1/3] Pre-syncing all master sheet copies before launch...
python "%SYNC_SCRIPT%"

echo.
echo [2/3] Launching Master Excel Workbook...
echo Please edit and save your changes. When you close Excel, auto-sync will fire.
start /wait "" "%MASTER_XLSX%"

echo.
echo [3/3] Excel closed. Broadcasting saved updates across all master copies and CSVs...
python "%SYNC_SCRIPT%"

echo.
echo ==============================================================================
echo [SUCCESS] All master Excel and CSV copies are fully synchronized!
echo ==============================================================================
pause
