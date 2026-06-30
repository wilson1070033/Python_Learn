ISBN = input().split()
for i in range(0, len(ISBN)):
    if ISBN[i] != 'X':
        ISBN[i] = int(ISBN[i])
    else:
        ISBN[i] = 10

for i in range(1, len(ISBN)):
    ISBN[i] += ISBN[i-1]
for i in range(1, len(ISBN)):
    ISBN[i] += ISBN[i-1]
if ISBN[-1] % 11 == 0:
    print("YES")
else:
    print("NO")