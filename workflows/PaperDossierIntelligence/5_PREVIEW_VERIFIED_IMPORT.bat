@echo off
setlocal
py -3 "%~dp0stage_verified_copies.py"
if errorlevel 1 pause

