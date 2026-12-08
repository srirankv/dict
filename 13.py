user = {"id": 42, "username": "jdoe", "email": "jdoe@example.com", "password": "s3cr3t", "joined": "2021-03-15"}

extract_list = ["id","username","email"]
extract_user = {key:user[key] for key in extract_list}

print(extract_user)