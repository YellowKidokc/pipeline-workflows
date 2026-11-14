$ErrorActionPreference = 'Stop'
$taskHome = Join-Path $env:LOCALAPPDATA 'David-OS\FIS_FOLDER'
$entry = Join-Path $PSScriptRoot 'run.py'
$osRoot = if ($env:DAVID_OS_ROOT) { $env:DAVID_OS_ROOT } else { Join-Path (Split-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -Parent) 'David-OSv3' }
$pythonPath = Join-Path $osRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $pythonPath)) { $pythonPath = (Get-Command python.exe).Source }
New-Item -ItemType Directory -Force -Path (Join-Path $taskHome 'logs') | Out-Null
$listener = Get-NetTCPConnection -State Listen -LocalPort 28280 -ErrorAction SilentlyContinue
if (-not $listener) {
    Start-Process -FilePath $pythonPath -ArgumentList @('"' + $entry + '"', '--home', '"' + $taskHome + '"', 'serve') -WindowStyle Hidden -RedirectStandardOutput (Join-Path $taskHome 'logs\server.log') -RedirectStandardError (Join-Path $taskHome 'logs\server-error.log') | Out-Null
}
Start-Process 'http://127.0.0.1:28280/fis/'
