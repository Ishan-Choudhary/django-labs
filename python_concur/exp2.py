import time, asyncio
from concurrent.futures import ThreadPoolExecutor

def network_call():
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)
    time.sleep(1)


if __name__ == "__main__":
    #1 IN A ROW
    start = time.perf_counter()
    network_call()
    end = time.perf_counter()
    print(f"Time taken in row(10x): {end - start:.4f}")

    #2 MULTITHREADED
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(time.sleep, 1) for _ in range(10)]
        result = [future.result() for future in futures]
    end = time.perf_counter()
    print(f"Time taken in multithreading(10x): {end - start:.4f}")
    
    #3 asyncio.gather
    async def run_gather():
        L = await asyncio.gather(
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
            asyncio.sleep(1),
        )

    #1 MULTITHREADED
    start = time.perf_counter()
    asyncio.run(run_gather())
    end = time.perf_counter()
    print(f"Time taken with asyncio.gather(10x): {end - start:.4f}")

