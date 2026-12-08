nested = {"a": 1, "b": {"c": 2, "d": {"e": 3, "f": 4}}}

#Answer Showed we need to use recursion
def modified_nest(d,prefix = ""):
    result = {}
    for k,v in d.items():
        new_key = f"{prefix}.{k}" if prefix else k
        if isinstance(v,dict):
            result.update(modified_nest(v,new_key))#recusrion
        else:
            result[new_key] = v #base condition??
    return result

print(modified_nest(nested))