import time
import subprocess
import sys

INTERVAL = 20
SCRIPT_PATH = "/Users/gyanshsaini/SKILLS/Project/Pandas Projects/Employee Cleaning Dataset/src/main.py"

while True:
    try:
        subprocess.run([sys.executable, SCRIPT_PATH], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Script encountered an error: {e}")

    time.sleep(INTERVAL)
