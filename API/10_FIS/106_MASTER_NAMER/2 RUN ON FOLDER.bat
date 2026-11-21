@echo off
setlocal
rem 106 MASTER NAMER: propose names for a series folder. Local, no API, renames nothing.
set "PY=python" & where py >nul 2>nul && set "PY=py -3"
set "ROOT=%~1"
if "%ROOT%"=="" set /p "ROOT=Drag the series folder here and press Enter: "
set "ROOT=%ROOT:"=%"
%PY% -X utf8 "%~dp0BACKSIDE\master_namer.py" "%ROOT%"
pause
