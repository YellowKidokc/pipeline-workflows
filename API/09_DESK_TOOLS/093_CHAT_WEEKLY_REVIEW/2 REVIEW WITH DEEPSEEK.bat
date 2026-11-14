@echo off
setlocal
set "PY=python"
where py >nul 2>nul && set "PY=py -3"
%PY% "%~dp0BACKSIDE\93_chat_weekly_review.py" --analyze --model deepseek
pause
