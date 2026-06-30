n = int(input())
for i in range(n):
    s = input()
    count = 0
    for j in s:
        count += ord(j)
    print(count)