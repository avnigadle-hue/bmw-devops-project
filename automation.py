import os
import logging
import time
from monitor import get_system_health

logging.basicConfig(
    filename=os.getenv("LOG_FILE", "system.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
THRESHOLD = int(os.getenv("THRESHOLD", "80"))
def check_system():

    data = get_system_health()

    for resource, usage in data.items():

        if usage >= THRESHOLD:
            message = f"High {resource} usage: {usage}%"
            logging.warning(message)
            print(message)

        else:
            message = f"Normal {resource} usage: {usage}%"
            logging.info(message)
            print(message)


while True:

    try:
        check_system()

    except Exception as e:
        logging.error(str(e))
        print("Error:", e)

    time.sleep(10)
