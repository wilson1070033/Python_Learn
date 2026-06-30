kb = [
    "`1234567890-=",
    "qwertyuiop[]\\",
    "asdfghjkl;'",
    "zxcvbnm,./",
    " "
]

sk = [
    "~!@#$%^&*()_+",
    "QWERTYUIOP{}|",
    "ASDFGHJKL:\"",
    "ZXCVBNM<>?",
    " "
]

pos = {}
for i, row in enumerate(kb):
    for j, c in enumerate(row):
        pos[c] = (i, j, 0)

for i, row in enumerate(sk):
    for j, c in enumerate(row):
        if c != ' ':
            pos[c] = (i, j, 1)

line = input()
result = []

for char in line:
    if char not in pos:
        result.append(char)
        continue

    row, col, shift = pos[char]
    current = sk if shift else kb

    if col + 1 < len(current[row]):
        result.append(current[row][col + 1])
    else:
        result.append(char)

print(''.join(result))