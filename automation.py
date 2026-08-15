import time
import subprocess
import sys

INTERVAL = 5  # Interval in seconds
SCRIPT_PATH = "./src/main.py"

while True:
    try:
        subprocess.run([sys.executable, SCRIPT_PATH], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Script encountered an error: {e}")

    time.sleep(INTERVAL)
