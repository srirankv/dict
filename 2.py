car = {"brand": "Toyota", "model": "Camry", "year": 2022, "color": "blue"}

car.pop("color")
print(car)
print(car.items())
print("Brand Exits: ", end = " ")
print("brand" in car)
print("Color Exists: ", end = " ")
print("color" in car)