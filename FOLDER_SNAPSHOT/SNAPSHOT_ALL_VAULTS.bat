@echo off
python "%~dp0vault_home.py" --snapshot --open --max-files 25000
pause
