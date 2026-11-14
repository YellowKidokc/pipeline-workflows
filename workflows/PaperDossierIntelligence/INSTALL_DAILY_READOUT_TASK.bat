@echo off
setlocal
set "RUN_AT=%~1"
if "%RUN_AT%"=="" set "RUN_AT=21:00"
schtasks /Create /TN "Theophysics Paper Dossier Readout" /SC DAILY /ST %RUN_AT% /TR "%~dp0DAILY_READOUT.bat" /F
if errorlevel 1 pause

