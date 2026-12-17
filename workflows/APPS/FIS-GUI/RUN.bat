@echo off
cd /d "%~dp0"
where node >nul 2>&1 || (echo Node.js 20+ required & pause & exit /b 1)
if not exist node_modules\.bin\vite.cmd (echo First run: installing dependencies... & call npm ci || (echo npm ci failed & pause & exit /b 1))
echo Starting FIS GUI at http://127.0.0.1:3000/
start "" "http://127.0.0.1:3000/"
npx vite --host 127.0.0.1 --port 3000 --strictPort
