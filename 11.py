roles = {"alice": "admin", "bob": "editor", "carol": "viewer"}

list_values = ["editor","manager"]

for value in list(roles.values()):
    if value in list_values:
        print(f"{value} Exists: True")
        list_values.remove(value)

for value in list_values:
    print(f"{value} Exists: False")

# print(f"Editor Exists: {"editor in roles.values()"})

