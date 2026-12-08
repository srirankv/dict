attributes = ["brand", "model", "year", "color"]
details = ["Honda", "Civic", 2023, "silver"]

output = {key: value for key,value in zip(attributes,details)}

print(output)
