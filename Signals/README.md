## Day 1: Signals

## Setting up signal
- You can use built in signals
- To register a signal, use the @receiver decorator
- Any receiver function must take 2 arguments: `sender` and `**kwargs`
- After registering receiver function, to actually connect it when app is initialized, do it in the ready function of your app.

> Note: READY FUNCTION RUNS IN THE FOLLOWING ORDER:
>
> 1. Django imports every app listed in INSTALLED_APPS, and instantiates its AppConfig class
>
> 2. Imports models module for every installed app. Registers all model classes in central app registry
>
> 3. Calls ready() method on each AppConfig instance
>
> 4. Marks registry ready. Django sets `apps.ready = True` once all ready methods finish running

## Transactions
```sh
>>> from django.db import transaction
>>> try:
...     with transaction.atomic():
...             Order.objects.create(item="biryani", amount=350)
...             raise ValueError("Payment gateway timed out!")
... except ValueError as e:
...     print("Caught error: ", e)
...
Sending email for Order #4: biryani
<Order: biryani - ₹350>
Caught error:  Payment gateway timed out!
```

- As soon as object is created our post save signal is triggered
- So the email is sent even though the actual transaction itself is rolled back


## Transaction with on commit
```sh
>>> try:
...     with transaction.atomic():
...         Order.objects.create(item="Biryani", amount=350)
...         raise ValueError("Payment gateway timed out!")
... except ValueError as e:
...     print("Caught error:", e)
...
<Order: Biryani - ₹350>
Caught error: Payment gateway timed out!
```

- WHen a request hits yoru django app, it gives that specific thread its own database connection object `django.db.connections['default']`
- Wrapping the send email with on_commit does this: It appends the lambda function that is passed to it, to a database connections run_on_commit list
- If transaction succeeds, it loops through the run_on_commit list and runs each function
- If transaction rollsback, then it wipes the run_on_commit list clean
