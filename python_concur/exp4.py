from concurrent.futures import ThreadPoolExecutor
import time
import threading


counter = 0
lock = threading.Lock()

def update_count():
    global counter
    for i in range(10**4):
        with lock:
            temp = counter #1. Read
            time.sleep(0) #2. Force swtich
            counter = temp + 1 #3. Write back stael value


with ThreadPoolExecutor(max_workers=2) as executor:
    futures = [executor.submit(update_count) for _ in range(2)]
    result = [future.result() for future in futures]

print(counter)
