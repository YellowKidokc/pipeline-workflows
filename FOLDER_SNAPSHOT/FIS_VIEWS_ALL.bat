@echo off
REM FIS keyword + graphic views. Double-click to pick a folder, or drag a folder onto this file.
REM Reads FIS scan pages in that folder; writes views to <folder>\_FIS_VIEWS and opens them.
REM (Rewritten 2026-11-08: old version had no picker and pointed at a script path that no longer exists.)
python "%~dp0fis_views.py" "%~1"
pause
