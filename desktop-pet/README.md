# Mochi the desktop pet

![Mochi](mochi.png)

Mochi is a little slime that sits on your screen and reacts to what you're doing. It cheers when you game, teases you about YouTube, and reminds you to take breaks. It's free: no AI, no screenshots, no internet needed. It only reads the **title** of the window you're using.

## Setup on Windows (one time)

1. **Install Python.** Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest version.
   When the installer opens, **tick "Add python.exe to PATH"** at the bottom before you click Install. This step is important.
2. **Download Mochi.** On GitHub, open this repo, switch to the branch with Mochi on it, click the green **Code** button, then **Download ZIP**. Unzip it.
3. **Start Mochi.** Open the `desktop-pet` folder and double-click **`start.bat`**.
   The first time, it downloads what it needs, which takes a minute. Then Mochi shows up in the bottom-right corner.

If Windows shows "Windows protected your PC", click **More info**, then **Run anyway**. It shows this for any file downloaded from the internet.

## Using Mochi

| Do this | What happens |
|---|---|
| Click Mochi | It reacts |
| Drag Mochi | Move it anywhere |
| Right-click Mochi | Menu: say something, quiet mode, quit |
| Close the black window | Mochi goes away |

## Make it yours

Open **`personality.py`** in Notepad (right-click, Open with, Notepad) and change anything:

- `NAME`: rename it
- `BODY_COLOR`: change its color
- Any of the lines: change what it says
- `REACTIONS`: add new apps for it to react to. Copy one of the `{ ... },` blocks and change the keywords and lines.

Save the file, close the black window, and double-click `start.bat` again to see your changes.

## Files

- `pet.py`: the code that draws and animates Mochi
- `personality.py`: everything Mochi says and when
- `start.bat`: double-click to run
- `requirements.txt`: the one add-on library Mochi needs (PySide6)
