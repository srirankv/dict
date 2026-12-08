main = {"a": 1, "b": 2, "c": 3, "d": 4}
subset = {"a": 1, "c": 3}
is_subset = subset.items() <= main.items()
print(is_subset)
# items1 = main.items()
# items2 = subset.items()

# intersection = items1 & items2

# if items2 == intersection:
#     print("Yes it is a subset")
# else:
#     print("No it is not a subset")

