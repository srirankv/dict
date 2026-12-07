inventory = {"apples": 10, "bananas": 5, "oranges": 8}

for key,value in list(inventory.items()):
    inventory.pop(key)

#instead of items its better to use .keys()

print(inventory)