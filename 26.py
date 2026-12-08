text = "the cat sat on the mat the cat"
result = {k: text.lower().count(k) for k in text.lower().split() }
print(result)


# word_count = {}
# for word in text.lower().split():
#     word_count[word] = word_count.get(word, 0) + 1