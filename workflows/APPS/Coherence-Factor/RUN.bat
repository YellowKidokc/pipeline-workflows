@echo off
cd /d "%~dp0"
where node >nul 2>&1 || (echo Node.js 20+ required & pause & exit /b 1)
if not exist node_modules\.bin\tsx.cmd (echo First run: installing dependencies... & call npm ci || (echo npm ci failed & pause & exit /b 1))
echo Starting Coherence-Factor at http://127.0.0.1:5000/
start "" "http://127.0.0.1:5000/"
set "NODE_ENV=development"
set "PORT=5000"
npx tsx server/index.ts
