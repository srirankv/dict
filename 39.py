dict1 = {"a": 10, "b": 20, "c": 30} 
dict2 = {"b": 5, "c": 15, "d": 25}
new_dict1 = dict1
from collections import Counter
new_dict1 = Counter()
# for k,v in dict2.items():
#     if k in new_dict1.keys():
#         new_dict1[k] += v
#     else:
#         new_dict1[k] = v

# print(new_dict1)

#Not satisfied with the above solution as i have directly used the refernce [] it can use runtime errors i should have used get/setdefault
#we can use counter to solve the above issue
for k,v in dict2.items():
    if k in list(new_dict1.keys()):
        new_dict1[k] = new_dict1.get(k,0)+v
    else:
        new_dict1[k] = v

print(new_dict1)