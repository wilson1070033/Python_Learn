sentence = input()
words = sentence.split()
unique = dict.fromkeys(word.lower() for word in words)
print(' '.join(unique.keys()))