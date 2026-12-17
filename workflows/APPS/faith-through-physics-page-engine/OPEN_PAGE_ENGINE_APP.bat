@echo off
setlocal
set "ENGINE_ROOT=D:\GitHub\faith-through-physics-page-engine"
set "ENGINE_URL=http://127.0.0.1:8971/"

for /f "tokens=5" %%P in ('netstat -ano ^| findstr /r /c:":8971 .*LISTENING"') do set "ENGINE_PID=%%P"
if not defined ENGINE_PID powershell -NoProfile -WindowStyle Hidden -Command "Start-Process -FilePath node -ArgumentList 'server.mjs' -WorkingDirectory '%ENGINE_ROOT%' -WindowStyle Hidden"

powershell -NoProfile -Command "$u='%ENGINE_URL%api/health'; for($i=0;$i -lt 30;$i++){try{$r=Invoke-RestMethod -Uri $u -TimeoutSec 1;if($r.ok){exit 0}}catch{};Start-Sleep -Milliseconds 250};exit 1"
if errorlevel 1 (
  echo Page Engine did not start. Run this file from a Command Prompt to inspect the error.
  pause
  exit /b 1
)
start "" "%ENGINE_URL%"
exit /b 0

