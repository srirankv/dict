scores = {"Alice": 88, "Bob": 95, "Carol": 72, "Dave": 95, "Eve": 84}

largest = max(scores.items(),key = lambda tuple: tuple[1])

print(largest)