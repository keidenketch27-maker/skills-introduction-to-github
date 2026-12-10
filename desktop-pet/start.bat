@echo off
cd /d "%~dp0"
echo Getting Mochi ready (the first time takes a minute)...
python -m pip install -r requirements.txt --quiet --disable-pip-version-check
echo Mochi is running! Close this window to say bye to Mochi.
python pet.py
pause
