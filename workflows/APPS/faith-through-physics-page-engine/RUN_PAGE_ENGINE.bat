@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Faith Through Physics Page Engine

set "ENGINE_ROOT=D:\GitHub\faith-through-physics-page-engine"

echo.
echo ============================================================
echo   FAITH THROUGH PHYSICS PAGE ENGINE
echo   Markdown + optional JSON to finished HTML
echo ============================================================
echo.

if not exist "%ENGINE_ROOT%\scripts\markdown-to-page.mjs" (
  echo ERROR: Engine not found at:
  echo %ENGINE_ROOT%
  echo.
  pause
  exit /b 1
)

where node >nul 2>nul
if errorlevel 1 (
  echo ERROR: Node.js is not available on PATH.
  echo.
  pause
  exit /b 1
)

set "PAPER_MD=%~1"
if not defined PAPER_MD set /p "PAPER_MD=Paste the full path to the Markdown paper: "
for %%I in ("%PAPER_MD%") do set "PAPER_MD=%%~I"
if not exist "%PAPER_MD%" (
  echo.
  echo ERROR: Markdown file not found:
  echo %PAPER_MD%
  echo.
  pause
  exit /b 1
)

echo.
set "SIDECAR=%~2"
if "%SIDECAR%"=="-" set "SIDECAR="
if "%~1"=="" set /p "SIDECAR=Optional JSON sidecar path, or press Enter for automatic/default: "
if defined SIDECAR for %%I in ("%SIDECAR%") do set "SIDECAR=%%~I"
if defined SIDECAR if not exist "%SIDECAR%" (
  echo.
  echo ERROR: JSON sidecar not found:
  echo %SIDECAR%
  echo.
  pause
  exit /b 1
)

set "PAGE_TEMPLATE=%~3"
if not defined PAGE_TEMPLATE (
  echo.
  echo Select the page family:
  echo   [1] Blue top-bar paper
  echo   [2] Black/gold structured MIM paper
  echo   [3] Full canonical research paper
  echo.
  choice /c 123 /n /m "Choose 1, 2, or 3: "
  if errorlevel 3 (
    set "PAGE_TEMPLATE=canonical"
  ) else if errorlevel 2 (
    set "PAGE_TEMPLATE=mim-blue"
  ) else (
    set "PAGE_TEMPLATE=blue-topbar"
  )
)
if /i not "%PAGE_TEMPLATE%"=="blue-topbar" if /i not "%PAGE_TEMPLATE%"=="mim-blue" if /i not "%PAGE_TEMPLATE%"=="canonical" (
  echo ERROR: Unknown page family "%PAGE_TEMPLATE%".
  pause
  exit /b 1
)

pushd "%ENGINE_ROOT%" || exit /b 1
echo.
echo Building normalized JSON and article HTML...
if defined SIDECAR (
  node scripts\markdown-to-page.mjs "%PAPER_MD%" "%SIDECAR%"
) else (
  node scripts\markdown-to-page.mjs "%PAPER_MD%"
)
if errorlevel 1 goto :failed

for /f "usebackq delims=" %%S in (`powershell -NoProfile -Command "$p='%PAPER_MD%'; $raw=Get-Content -LiteralPath $p -Raw; if($raw -match '(?ms)^---\s*.*?^slug:\s*[''\"'']?([^\r\n''\"'']+)'){ $matches[1].Trim() } else { $name=[IO.Path]::GetFileNameWithoutExtension($p); ($name.ToLowerInvariant() -replace '[^a-z0-9]+','-').Trim('-') }"`) do set "PAGE_SLUG=%%S"

if not defined PAGE_SLUG goto :failed
set "PAGE_JSON=out\%PAGE_SLUG%\page.json"
if not exist "%PAGE_JSON%" goto :failed

echo Rendering %PAGE_TEMPLATE% page...
node scripts\render-page.mjs --template %PAGE_TEMPLATE% --json "%PAGE_JSON%"
if errorlevel 1 goto :failed

set "RESULT=%ENGINE_ROOT%\out\%PAGE_SLUG%\index.html"
echo.
echo SUCCESS
echo Finished page:
echo %RESULT%
echo.
start "" "%RESULT%"
popd
pause
exit /b 0

:failed
echo.
echo BUILD STOPPED. No source paper was changed.
echo Review the error above; partial generated files remain under the out folder.
echo.
popd
pause
exit /b 1

