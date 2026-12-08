import time
data = {"name": "Alice", "age": None, "city": "Paris", "score": None}

for k,v in list(data.items()):
    if v == None:
        data.pop(k)
cleaned = {k: v for k,v in data.items() if v is not None}
print(cleaned)
time.sleep(2)
print("\n")
print(data)