# fullscrshot
Python script that saves full screen into file

## Why this script is needed, if everyone can use PrintScreen button
The problem in MS Windows is that OS takes screenshot from logical pixels.
It means that for the screen 3840x2160 and UI Scale 200%, the resulting
bitmap will be 1920x1080 pixels, unusable to write UI automating tasks.
This script grabs target device pixels.

## Environment installation to run this scripts
1) Python 3
2) ```python -m pip install pyautogui```  -- to install the library ```pyautogui``` thats performs all the magic
3) ```python -m pip install pyscreeze Pillow opencv-python```

## How to use
python fullscrshot.py
python fullscrshot.py <directory-to-save-image>
python fullscrshot.py <directory-to-save-image> <delayseconds>

First version tries to save image into C:\Temp directory.
Image name is YYMMDD-hhmmss.PNG

If you provide a directory as argument, you should take care,
that the directory exists.

Delay needed, if you want to grap the screenshot while opening some focus sensitive
UI objects (i. e. listbox in a browser).

To simplify the use of this utility, one can create a pair of shotcuts on the desktop,
with properties like:
```
C:\Users\nan\AppData\Local\Microsoft\WindowsApps\python.exe C:\Prjs\fullscrshot\fullscrshot.py C:\Temp\fullscrshot
```
or
```
C:\Users\nan\AppData\Local\Microsoft\WindowsApps\python.exe C:\Prjs\fullscrshot\fullscrshot.py C:\Temp\fullscrshot 5
```
