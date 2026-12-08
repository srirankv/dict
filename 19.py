scores = {"Alice": 82, "Bob": 45, "Carol": 91, "Dave": 58, "Eve": 73}

# for key in list(scores.keys()):
#     if scores[key] <= 60:
#         scores.pop(key)

passing = {k:v for k,v in scores.items() if v > 60}

print(passing)