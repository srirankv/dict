keys = ["name", "age", "city"] 
values = ["Bob", 25, "London"]

dict = {}

for key,value in zip(keys,values):
    dict[key] = value

print(dict)