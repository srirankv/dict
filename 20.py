stock = {"apples": 34, "bananas": 12, "oranges": 57, "grapes": 8, "mangoes": 23}

# lowest = min(stock,key = stock.get)
lowest = min(stock.items(),key = lambda item: item[1])
print("Lowest Stock Item: ",lowest)