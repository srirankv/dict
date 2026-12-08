data = {"banana": 3, "apple": 5, "cherry": 1, "date": 4}

new_data = {k: v for k,v in sorted(data.items(),key = lambda item: item[0]) }

print(new_data)

#new_data = dict(sorted(data))