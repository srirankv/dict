import copy
original = {"name": "Alice", "scores": [90, 85, 92]}

shallow = copy.copy(original)
shallow["name"] = "Arc"
shallow["scores"].append(97)
print("Shallow: ",shallow)
print("Original: ",original)

print("\n\n")
deep = copy.deepcopy(original)
deep["scores"].append(98)
print("Deep: ",deep)
print("Original: ",original)

