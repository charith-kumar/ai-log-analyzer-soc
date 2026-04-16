import time
import random
import os

# Always write to the SAME file your backend reads
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "data", "logs.txt")

ips = ["192.168.1.2", "10.0.0.1", "172.16.0.3"]

print("Writing logs to:", LOG_FILE)

try:
    while True:
        ip = random.choice(ips)
        action = random.choice(["login success", "login failed"])
        hour = random.randint(0, 23)

        log = f"{ip} - {action} - {hour}:00\n"

        with open(LOG_FILE, "a") as f:
            f.write(log)

        print("New log added:", log.strip())

        time.sleep(3)

except Exception as e:
    print("Generator error:", e)
    input("Press Enter to exit...")