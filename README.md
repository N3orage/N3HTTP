# N3HTTP
Just OOP exercise, thought it was worth sharing though! :D
I might actually try and make this good eventually.
Until then, this is it, little toy.

```py
## code example
from client import N3Client

n3=N3Client()

res=n3.send("GET", "https://httpbin.org/get")
print(res.status)
```
