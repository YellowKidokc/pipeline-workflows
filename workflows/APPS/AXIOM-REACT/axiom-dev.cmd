@echo off
cd /d "%~dp0"
set "NODE_ENV=development"
set "PORT=5001"
npx tsx server/index.ts
