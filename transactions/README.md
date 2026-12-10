# Transactions and locking in Django
---
> Build:
>
>1. Point Django at your Docker Postgres. 
>
>2.An Account with a balance; two shells each read it, sleep 10 s and save balance + 100.
>
>3.Fix with F("balance") + 100, then with transaction.atomic() and select_for_update().
>
>4.A Job model with two worker scripts, each looping inside atomic() with select_for_update(skip_locked=True) to claim a pending job.
---

## *Preface*
```sh
>>> from Bank.models import Account
>>> Account.objects.create(name="John", bal=3000)
<Account: John - 3000>
```

## 1.] Update balances normally
```py
import time
a1 = Account.objects.get(id = 1)
time.sleep(10)
a1.bal += 100
a1.save()

print(a1)
```

- Shell 1
```sh
>>> import time
>>> a1 = Account.objects.get(id = 1)
>>> time.sleep(10)

>>> a1.bal += 100
>>> a1.save()
>>>
>>> print(a1)
John - 3100
```

- Shell 2
```sh
>>> import time
>>> a1 = Account.objects.get(id = 1)
>>> time.sleep(10)

>>> a1.bal += 100
>>> a1.save()
>>>
>>> print(a1)
John - 3100
```


## 2.] Fix with F()
```py
import time
from django.db.models import F

a1 = Account.objects.get(id = 1)
time.sleep(10)

a1.bal = F("bal") + 10
a1.save()
a1.refresh_from_db()

print(a1)
```

- Shell 1
```py
>>> import time
>>> from django.db.models import F
>>>
>>> a1 = Account.objects.get(id = 1)
>>> time.sleep(10)
>>>
>>> a1.bal = F("bal") + 10
>>> a1.save()
>>> a1.refresh_from_db()
>>>
>>> print(a1)
John - 3110
```

- Shell 2
```py
>>> import time
>>> from django.db.models import F
>>>
>>> a1 = Account.objects.get(id = 1)
>>> time.sleep(10)
>>>
>>> a1.bal = F("bal") + 10
>>> a1.save()
>>> a1.refresh_from_db()
>>>
>>> print(a1)
John - 3120
```

## 3.] Fix with transaction.atomic() and select_for_update()
```py
from Bank.models import Account
from django.db import transaction
import time

try:
    with transaction.atomic():
        a1 = Account.objects.select_for_update().get(id = 1)
        time.sleep(10)
        a1.bal += 100
        a1.save()
except Exception as e:
    print("ERROR! Rolled back")
    print(f"ERROR NAME: {e}")
```

- Shell 1 (Original balance is 3200)
```sh
>>> from django.db import transaction
>>> import time
>>>
>>> try:
...     with transaction.atomic():
...         a1 = Account.objects.select_for_update().get(id = 1)
...         time.sleep(10)
...         a1.bal += 100
...         a1.save()
... except Exception as e:
...     print("ERROR! Rolled back")
...     print(f"ERROR NAME: {e}")
...
>>> Account.objects.get(id = 1)
<Account: John - 3400>
```

- Shell 2
```sh
>>> from django.db import transaction
>>> import time
>>>
>>> try:
...     with transaction.atomic():
...         a1 = Account.objects.select_for_update().get(id = 1)
...         time.sleep(10)
...         a1.bal += 100
...         a1.save()
... except Exception as e:
...     print("ERROR! Rolled back")
...     print(f"ERROR NAME: {e}")
...
>>> Account.objects.get(id = 1)
<Account: John - 3400>
```

- **Note:** If select_for_update() has been used, QUERYSET CANNOT BE ACCESSED OUTSIDE A TRANSACTION. This error is thrown:
> `django.db.transaction.TransactionManagementError: select_for_update cannot be used outside of a transaction.`

## 4.] Worker script with skip_locked = True
- *Refer to workers.py for code*
- Seed:
```py
from Bank.models import Job

for i in range(1, 7):
    Job.objects.create(name=f"Job {i}")
```

- Shell 1
```sh
❯ sudo docker compose exec backend python3 -m Bank.workers 1
[Worker 1] Claimed Job 1
[Worker 1] Finished Job 1
[Worker 1] Claimed Job 3
[Worker 1] Finished Job 3
[Worker 1] Claimed Job 5
[Worker 1] Finished Job 5
[Worker 1] No pending jobs left. Exiting.
```

- Shell 2
```sh
❯ sudo docker compose exec backend python3 -m Bank.workers 2
[Worker 2] Claimed Job 2
[Worker 2] Finished Job 2
[Worker 2] Claimed Job 4
[Worker 2] Finished Job 4
[Worker 2] Claimed Job 6
[Worker 2] Finished Job 6
[Worker 2] No pending jobs left. Exiting.
```
