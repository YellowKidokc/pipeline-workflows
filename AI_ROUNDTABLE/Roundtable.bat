@echo off
rem Start a roundtable. Type the topic when asked, or drag a .md brief onto this file.
if "%~1"=="" (
  set /p TOPIC=Topic: 
  python "%~dp0roundtable.py" "%TOPIC%"
) else (
  python "%~dp0roundtable.py" --file "%~1"
)
pause
