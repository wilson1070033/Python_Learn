answer = input()
while True:
    n = input()
    if n == "0000":
        break
    A = 0
    B = 0
    for i in range(4):
        if n[i] == answer[i]:
            A += 1
        elif n[i] in answer:
            B += 1
    print(f"{A}A{B}B")