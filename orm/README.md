# ORM and the N + 1 problem
---
- QuerySets are lazy, they are only run ON evaluation
- Their results are cached
- However callable attributes cause DB lookups every time
- Slicing a queryset is also lazy *unless step parameter* is used
---


## N + 1 problem
- You can run a query once. This will return a list of results
- But to gain information about any foreign key attribute you need to run a query on *each individual row* of the result
- For example:

```py
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as ctx:
     for i in Book.objects.all():
         print(f"Book {i.name} Author: {i.author.name}")

print(f"Total queries run: {len(ctx)}")
```
- **Result**
```sh
...
Total queries run: 1001
```

- **REASON**
    1. n is the number of rows, which was 1000. 1st query is `Book.objects.all()`.
    2. For *EACH* row, they now have to run a separate query to get attributes of the author, (i.e. author name)
    3. These are the 1000 or n queries
    4. Hence total queries run is n + 1

## select_related
- A fix to the n + 1 problem. Works for OneToOne or ForeignKey fields
- Specify the field for which data is needed, and it is fetched in one go
- Example:
```py
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as ctx:
     for i in Book.objects.all().select_related("author"):
         print(f"Book {i.name} Author: {i.author.name}")

print(f"Total queries run: {len(ctx)}")
```

- **Result**
```sh
...
Total queries run: 1
```
- Works by fetching the data on author as well in one go when doing the initial `SELECT *` query


## prefetch_related
- Meant specifically for ManyToMany or reverse Foreign key that is ManyToOne
- For ManyToMany fields, Django automatically creates a *hidden* join table. a "through" table. You can access it through `Model.ManyToManyField.through`
- How `prefetch_related` works (2 queries + Python stitching):
    1. **Query 1:** Fetches the main objects (`SELECT * FROM Book`) and collects their `id`S
    2. **Query 2:** Runs a single bulk query on the join/related table using `WHERE book_id IN (1, 2, ..., 1000)` instead of running 1000 seperate `WHERE book_id = ?` queries inside the loop
    3. **In Python:** Groups the fetched tags by `book_id` and attaches them to a cache on each `Book` object (`_prefetched_objects_cache`), so `books.tags.all()` hits memory instead of the DB

- Example:

```py
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as ctx:
     for i in Book.objects.all().prefetch_related("tags"):
         print(f"Book {i.name}, Tags: {i.tags.name}")

print(f"Total queries run: {len(ctx)}")
```

- **Result**
```sh
...
Total queries run: 2
```


## F() Expression
- Using F prevents race conditions. Becuase F pushes the field lookup and calculation directly down into the SQL Query, so the database engine executes it rather than Python

```py
product.count = F("count") + 1
product.save()
product.refresh_from_db()

# OR MORE SAFELY

Product.objects.filter(id = product.id).update(count = F("count") + 1)
```

- F represents the model field **value**, transformed model field value, or annotated column


## Q() object
- Represents an SQL Condition
```py
Project.objects.filter(Q(type = "Edible") | Q(type = "Read", format = "Digital"))
```

- Can use | (OR), & (AND), ~ (NOT), ^ (XOR)


## .explain()
> Gives detailed information on how database executes a query, including how indexes and joins are used
- Will help write more efficient queries


## .annotate()
- Temporary, calculated field added to each object in a QuerySet using the .annotate() method

> Each object can be annotated with:
>
> 1. A simple value, via Value();
> 
> 2. A reference to a field on the model (or any related models), via F();
>
> 3. A boolean, via Q()
>
> 4. A result from an aggregate expression (averages, sums, etc.) computed over the objects that are related to the objects in the QuerySet.

- For example count:
```sh
>>> from django.db.models import Count
>>> q = Author.objects.all().annotate(book_count = Count("book"))
>>> q[0].book_count
3
```
