import queue
import threading
import time
import logging

def process(device):
    time.sleep(0.5)
    if device == "B":
        raise ValueError(f"{device} failed:device {device} error")
    else:
        logging.info(f"{device} success")


def scheduler(devices, worker_count):
    results = []
    if type(worker_count) is not int:
        raise TypeError("worker_count must be an integer")
    elif worker_count <= 0:
            raise ValueError("worker_count must be greater than 0")
    q = queue.Queue()
    lock = threading.Lock()
    success = 0
    failed = 0
    threads = []

    for i in devices:
        q.put(i)

    def consumer():
        nonlocal success, failed
        while True:
            device = q.get()
            try:
                if device is not None:
                    process(device)
                    with lock:
                        results.append({"device":device,"status":"success","error":None})
                        success += 1
                else:
                    break
            except ValueError as e:
                with lock:
                    results.append({"device":device,"status":"failed","error":str(e)})
                    failed += 1
                logging.error(str(e))
            finally:
                logging.debug(f"{device} finished")
                q.task_done()

    for i in range(worker_count):
        th = threading.Thread(target=consumer)
        threads.append(th)
        q.put(None)

    start = time.perf_counter()

    for th in threads:
        th.start()
    for th in threads:
        th.join()
    end = time.perf_counter()
    elapsed = end - start
    total = success + failed
    q.join()
    return{"success":success,
           "failed":failed,
           "total":total,
           "elapsed":elapsed,
           "results":results}

if __name__ == "__main__":
    u1 = logging.StreamHandler()
    u2 = logging.FileHandler("scheduler.log","a","utf-8")
    u1.setLevel(logging.INFO)
    u2.setLevel(logging.DEBUG)
    logging.basicConfig(level=logging.DEBUG,
                            format="[%(asctime)s] [%(levelname)s] [%(threadName)s] [%(message)s]",
                            datefmt="%Y-%m-%d %H:%M:%S",
                            handlers=[u1,u2])
    result1 = scheduler(["A","B","C"],2)
    result2 = scheduler(["D","E"],4)
    print(result1)
    print(result2)
    for i in result1["results"]:
        print(i["device"], i["status"])
