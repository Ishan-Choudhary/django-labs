from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import time

def cpu_heavy():
    '''
        CPU HEAVY FUNCTION
    '''
    return sum(i * i for i in range(10**7))

if __name__ == "__main__":
    start = time.perf_counter()
    results_seq = [cpu_heavy() for _ in range(4)]
    end = time.perf_counter()
    print(f"Sequential (4x): {end - start:.4f} seconds")


    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(cpu_heavy) for _ in range(4)]
        results_thread = [f.result() for f in futures]
    end = time.perf_counter()
    print(f"Multithreaded (4x): {end - start:.4f} seconds")


    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(cpu_heavy) for _ in range(4)]
        results_thread = [f.result() for f in futures]
    end = time.perf_counter()
    print(f"Multiprocessing (4x): {end - start:.4f} seconds")
