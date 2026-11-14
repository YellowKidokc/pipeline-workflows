@echo off
set "PICKER=%TEMP%\pick_vault_%RANDOM%.ps1"
>"%PICKER%" echo Add-Type -AssemblyName System.Windows.Forms
>>"%PICKER%" echo $d=New-Object System.Windows.Forms.FolderBrowserDialog
>>"%PICKER%" echo $d.Description='Choose an Obsidian vault root'
>>"%PICKER%" echo if($d.ShowDialog() -eq 'OK'){[Console]::Write($d.SelectedPath)}
for /f "usebackq delims=" %%I in (`powershell -NoProfile -ExecutionPolicy Bypass -File "%PICKER%"`) do set "VAULT=%%I"
del "%PICKER%" 2>nul
if not defined VAULT exit /b 1
copy /Y "%~dp0_VAULT_SNAPSHOT_LAUNCHER.bat" "%VAULT%\CREATE_VAULT_SNAPSHOT.bat" >nul
echo Installed: %VAULT%\CREATE_VAULT_SNAPSHOT.bat
pause
