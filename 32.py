words = {"a": "banana", "b": "kiwi", "c": "strawberry", "d": "fig"}

sort_words = dict(sorted(words.items(), key=lambda item: len(item[1])))
#sort_words = {k: v for k,v in sorted(words.items(),key=lambda item: len(item[1]))}
print(sort_words)