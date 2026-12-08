# Used Hint here

data = {"a": 1, "b": 2, "c": 3, "d": 2}
v = list(data.values())
# v = []
# for value in data.values():
#     v.append(value)
if len(set(v)) == len(data.values()):
    print("Yes it has all unique values")
else:
    print("No it doesnt have all unique values")