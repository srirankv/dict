original = {"a": 1, "b": 2, "c": 3}

reverse_original = {v: k for k,v in original.items()}

print(reverse_original)