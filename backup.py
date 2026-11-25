import os
import shutil
from pathlib import Path
from datetime import datetime

def backup_logs():

    source = Path("system.log")
    folder = Path("backups")

    if not source.exists():
        print("Log file does not exist")
        return

    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    destination = folder / f"system_{timestamp}.log"

    shutil.copy2(source, destination)

    size = os.path.getsize(destination)

    print("Backup successful")
    print("Location:", destination)
    print("File size:", size, "bytes")

if __name__ == "__main__":
    backup_logs()