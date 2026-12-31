import subprocess
import time
import re
import logging

targets = ["127.0.0.1", "223.5.5.5"]


def ping_target(ip):
    result = subprocess.run(
        ["ping", "-n", "1", "-w", "1000", ip],
        capture_output=True, encoding="gbk"
    )
    match = re.search(r"时间([=<])(\d+)ms", result.stdout)
    if match is not None:
        return f"{match.group(1)}{match.group(2)}ms"
    return None


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] [%(threadName)s] [%(message)s]",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler("network.log", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
    while True:
        for i in targets:
            latency = ping_target(i)
            if latency is not None:
                logging.info(f"{i} ONLINE latency{latency}")
            else:
                logging.warning(f"{i} NO_REPLY")
        time.sleep(30)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("监测已停止")
