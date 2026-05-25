import sys
import pyautogui
import time
from datetime import datetime

def main():
    targetDir = r"C:\Temp"

    if len(sys.argv) in (2, 3) :
        targetDir = sys.argv[1]

    if len(sys.argv) == 3 :
        time.sleep(float(sys.argv[2]))  # sleep before taking screenshot

    screenshot_name = datetime.now().strftime("%y%m%d-%H%M%S") + ".PNG"
    screenshot_path = targetDir + '\\' + screenshot_name

    pyautogui.screenshot(screenshot_path)
    print(f"fullscrshot: saving screenshot to {screenshot_path}")

if __name__ == "__main__":
    main()
