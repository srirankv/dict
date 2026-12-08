text = "hello world"
#dict{}
# for char in text:
#     dict[char] = text.count(char)

dict = {char: text.count(char) for char in text}
print(dict)
