product = {"id": 101, "name": "Laptop", "price": 999, "stock": 50, "warehouse": "A3"}

removal_list = ["stock","warehouse"]

for key in removal_list:
    product.pop(key)
    #product.pop(key,None)

print(product)