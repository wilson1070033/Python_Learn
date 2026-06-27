words = input().split()
count = {}
alphabet_list = [chr(i) for i in range(ord('a'), ord('z') + 1)]
for word in words:
    word = word.lower()
    for alphabet in word:
        count[alphabet] = count.get(alphabet, 0) + 1
print(len(words))
for i in alphabet_list:
    if i in count:
        print(i + " : " + str(count[i]))