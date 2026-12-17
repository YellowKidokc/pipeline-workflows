@echo off
setlocal EnableExtensions
title Coherence-Factor - Kimi

set "HERE=%~dp0"
set "SRC=%HERE:~0,-1%"
set "DST=%LOCALAPPDATA%\Coherence-Factor"

if not exist "%SRC%\package.json" (
  echo Could not find the app in:
  echo %SRC%
  pause
  exit /b 1
)

where node >nul 2>&1
if errorlevel 1 (
  echo Node.js is required but was not found on PATH.
  echo Install Node.js LTS, then run this launcher again.
  pause
  exit /b 1
)

powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1',5000); $c.Close(); exit 0 } catch { exit 1 }" >nul 2>&1
if not errorlevel 1 (
  echo Coherence-Factor is already running at http://127.0.0.1:5000/
  start "" "http://127.0.0.1:5000/"
  exit /b 0
)

REM --- Mirror the app from the network share to local disk ---------------
REM Same UNC-share constraint as the FIS GUI: vite/esbuild need local disk.
REM The share remains the source of truth; this syncs on every launch.
robocopy "%SRC%" "%DST%" /E /FFT /XD node_modules .git dist .local /NFL /NDL /NJH /NJS /NP
if errorlevel 8 (
  echo Sync from the network share failed. The app was not started.
  pause
  exit /b 1
)

set "NEED_CI="
if not exist "%DST%\package-lock.json" set "NEED_CI=1"
if not exist "%DST%\node_modules\.bin\tsx.cmd" set "NEED_CI=1"
if not defined NEED_CI if exist "%DST%\node_modules\.package-lock.json" (
  powershell -NoProfile -Command "exit [int]((Get-Item '%DST%\package-lock.json').LastWriteTime -gt (Get-Item '%DST%\node_modules\.package-lock.json').LastWriteTime)" >nul 2>&1
  if errorlevel 1 set "NEED_CI=1"
)
if defined NEED_CI (
  echo First run or dependencies changed: installing npm packages locally...
  pushd "%DST%"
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
REM launcher sets NODE_ENV in cf-dev.cmd and invokes tsx from there.
echo Starting Coherence-Factor at http://127.0.0.1:5000/
start "Coherence-Factor dev server" cmd /k "%DST%\cf-dev.cmd"

set "PORT_UP="
for /l %%i in (1,1,60) do (
  powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1',5000); $c.Close(); exit 0 } catch { exit 1 }" >nul 2>&1
  if not errorlevel 1 ( set "PORT_UP=1" & goto :PORT_DONE )
  %SystemRoot%\System32\timeout.exe /t 1 /nobreak >nul
)
:PORT_DONE

if defined PORT_UP (
  start "" "http://127.0.0.1:5000/"
  exit /b 0
) else (
  echo The dev server did not answer on 127.0.0.1:5000 within 60 seconds.
  echo Check the "Coherence-Factor dev server" window for errors.
  pause
  exit /b 1
)
