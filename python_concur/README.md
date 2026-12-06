# Day 0: Python concurrency
---
1. A CPU-heavy function that takes 2 to 3 seconds; time it run 4 times in a row, with 4 threads, and with 4 processes.
2. Ten calls of time.sleep(1) as a fake network call: in a row, with 10 threads, with asyncio.gather. 
3. In the asyncio version swap asyncio.sleep for time.sleep.
4. Two threads each adding 1 to a shared counter a million times; fix with threading.Lock.
---


## Experiment 1 Results
- Run 1
Sequential (4x): 1.1095 seconds
Multithreaded (4x): 1.2307 seconds
Multiprocessing (4x): 0.3579 seconds

- Run 2
Sequential (4x): 1.0683 seconds
Multithreaded (4x): 1.1914 seconds
Multiprocessing (4x): 0.3545 seconds

- Run 3
Sequential (4x): 1.0503 seconds
Multithreaded (4x): 1.1878 seconds
Multiprocessing (4x): 0.4026 seconds

-Run 4
Sequential (4x): 1.0495 seconds
Multithreaded (4x): 1.2136 seconds
Multiprocessing (4x): 0.3694 seconds

-Run 5
Sequential (4x): 1.1144 seconds
Multithreaded (4x): 1.1735 seconds
Multiprocessing (4x): 0.3645 seconds


## Experimetn 2 Results
Time taken in row(10x): 10.0059
Time taken in multithreading(10x): 1.0039
Time taken with asyncio.gather(10x): 1.0030


- Multithreading, 10 cooks for each 10 jobs
- Asyncio, 1 cook, 10 jobs started simultaneously. (started simulatneous using **gather**)

## Experiment 3 Results
Time taken in row(10x): 10.0033
Time taken in multithreading(10x): 1.0028
Time taken with asyncio.gather(10x): 10.0033

- time.sleep is a BLOCKING CALL


## Experiment 4 Results
1. Without Lock
❯ python3 exp4.py
10000

2. With Lock
❯ python3 exp4.py
20000


- Code had to be written to force a blocking call. Because modern python optimizes standard counter += 1 so tightly, that thread rarely gets interrupted mid operation. To trigger race condition we had to break it down, and force a context swtich
