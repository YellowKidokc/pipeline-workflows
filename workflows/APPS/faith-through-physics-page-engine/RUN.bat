@echo off
cd /d "%~dp0"
where node >nul 2>&1 || (echo Node.js 18+ required & pause & exit /b 1)
echo Starting Page Engine at http://127.0.0.1:8971/
start "" "http://127.0.0.1:8971/"
node server.mjs
