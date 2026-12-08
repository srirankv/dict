from itertools import groupby
words = ["apple", "avocado", "banana", "blueberry", "cherry", "apricot"]

new_words = {k: list(v) for k,v in groupby(sorted(words),key = lambda word:word[0])}

print(new_words)

# The Bottom is the answer according to the Pynative but i saw an answer online that we can solve it using itertools 
# grouped = {}
# for word in words:
#     letter = word[0]
#     grouped.setdefault(letter, []).append(word)

# print(grouped)