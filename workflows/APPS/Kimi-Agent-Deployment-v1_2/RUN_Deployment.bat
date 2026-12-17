@echo off
setlocal EnableExtensions
title Kimi Agent Deployment v1_2 - Kimi

set "APP_DIR=%~dp0"
set "PORT=5174"

powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1',%PORT%); $c.Close(); exit 0 } catch { exit 1 }" >nul 2>&1
if not errorlevel 1 (
  echo Kimi Agent Deployment is already being served at http://127.0.0.1:%PORT%/
  start "" "http://127.0.0.1:%PORT%/"
  exit /b 0
)

where python >nul 2>&1
if errorlevel 1 (
  echo Python is required to serve this static site but was not found on PATH.
  pause
  exit /b 1
)

echo Serving Kimi Agent Deployment at http://127.0.0.1:%PORT%/
start "Kimi Agent Deployment server" /d "%APP_DIR%" python -m http.server %PORT% --bind 127.0.0.1

set "PORT_UP="
for /l %%i in (1,1,30) do (
  powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1',%PORT%); $c.Close(); exit 0 } catch { exit 1 }" >nul 2>&1
  if not errorlevel 1 ( set "PORT_UP=1" & goto :PORT_DONE )
  %SystemRoot%\System32\timeout.exe /t 1 /nobreak >nul
)
:PORT_DONE

if defined PORT_UP (
  start "" "http://127.0.0.1:%PORT%/"
  exit /b 0
) else (
  echo The server did not answer on 127.0.0.1:%PORT% within 30 seconds.
  echo Check the "Kimi Agent Deployment server" window for errors.
  pause
  exit /b 1
)
