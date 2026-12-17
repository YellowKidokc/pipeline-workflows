@echo off
setlocal EnableExtensions
title AXIOM-REACT - Kimi

set "APP_DIR=%~dp0"
set "PORT=5001"

where node >nul 2>&1
if errorlevel 1 (
  echo Node.js is required but was not found on PATH.
  pause
  exit /b 1
)

powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1',%PORT%); $c.Close(); exit 0 } catch { exit 1 }" >nul 2>&1
if not errorlevel 1 (
  echo AXIOM-REACT is already running at http://127.0.0.1:%PORT%/
  start "" "http://127.0.0.1:%PORT%/"
  exit /b 0
)

if not exist "%APP_DIR%node_modules\.bin\tsx.cmd" (
  echo First run: installing the pinned npm dependencies...
  pushd "%APP_DIR%"
  call npm ci --registry=https://registry.npmjs.org
  if errorlevel 1 (
    popd
    echo npm ci failed. The app was not started.
    pause
    exit /b 1
  )
  popd
)

REM The "dev" npm script uses Unix env syntax that cmd cannot run, so the
REM launcher sets NODE_ENV and PORT in axiom-dev.cmd and runs tsx from there.
echo Starting AXIOM-REACT at http://127.0.0.1:%PORT%/
start "AXIOM-REACT dev server" cmd /k "%APP_DIR%axiom-dev.cmd"

set "PORT_UP="
for /l %%i in (1,1,60) do (
  powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1',%PORT%); $c.Close(); exit 0 } catch { exit 1 }" >nul 2>&1
  if not errorlevel 1 ( set "PORT_UP=1" & goto :PORT_DONE )
  %SystemRoot%\System32\timeout.exe /t 1 /nobreak >nul
)
:PORT_DONE

if defined PORT_UP (
  start "" "http://127.0.0.1:%PORT%/"
  exit /b 0
) else (
  echo The dev server did not answer on 127.0.0.1:%PORT% within 60 seconds.
  echo Check the "AXIOM-REACT dev server" window for errors.
  pause
  exit /b 1
)
