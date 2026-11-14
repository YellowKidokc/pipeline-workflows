@echo off
setlocal
rem Run the Axiom Operator Map station on this station's INBOX.
set "SYS=%~dp0"
:findsys
if exist "%SYS%_system\engine\menu.py" goto :sysok
for %%I in ("%SYS%..") do set "UP=%%~fI"
if not "%UP:~-1%"=="\" set "UP=%UP%\"
if /i "%UP%"=="%SYS%" echo Cannot find the _system folder above %~dp0 & pause & exit /b 1
set "SYS=%UP%"
goto :findsys
:sysok
set "SYS=%SYS%_system\"
set "PY=python" & where py >nul 2>nul && set "PY=py -3"
%PY% "%SYS%engine\button.py" here "%~dp0."
pause
