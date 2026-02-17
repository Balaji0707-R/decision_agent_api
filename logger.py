import datetime

LOG_FILE = "reasoning_log.txt"

def log_step(title: str, content: str):
    with open(LOG_FILE, "a") as f:
        f.write(f"\n[{datetime.datetime.now()}] {title}\n")
        f.write(content + "\n")
