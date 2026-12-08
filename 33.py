data = {"fruits": ["apple", "banana", "cherry"], "vegs": ["carrot"], "grains": ["rice", "wheat"]}

k = max(data.items(),key=lambda item: len(item[1]))

print(k[0])
print(k)

