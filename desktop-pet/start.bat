@echo off
cd /d "%~dp0"

rem Find Python ("py" is the Windows launcher, "python" is the usual name)
set PY=
where py >nul 2>nul && set PY=py
if not defined PY (where python >nul 2>nul && set PY=python)
if not defined PY (
  echo Could not find Python. Install it from python.org and tick "Add python.exe to PATH".
  pause
  exit /b
)
echo Using Python:
%PY% --version

echo.
echo Getting Mochi ready (the first time takes a few minutes)...
%PY% -m pip install -r requirements.txt --disable-pip-version-check
if errorlevel 1 (
  echo.
  echo *** Setting up Mochi failed. Take a screenshot of this window and send it to Claude. ***
  pause
  exit /b
)

echo.
echo Starting Mochi! Keep this window open. Close it to say bye to Mochi.
%PY% pet.py 2> error-log.txt
if errorlevel 1 (
  echo.
  echo *** Mochi crashed. Here is the error: ***
  type error-log.txt
  echo.
  echo Take a screenshot of this window and send it to Claude.
)
pause
