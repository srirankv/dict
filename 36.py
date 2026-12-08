original = {"a": 1, "b": 2, "c": 1, "d": 3, "e": 2}

reverse = {}

for k,v in original.items():
    reverse.setdefault(v,[]).append(k)

#It is better to use set default get update pop

print(reverse)