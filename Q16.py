while True:
    try:
        a = input()
        b = input()
    except EOFError:
        break
    count = 0
    for i in range(len(b) - len(a) + 1):
        if b[i:i + len(a):1] == a:
            count += 1
    print(count)

