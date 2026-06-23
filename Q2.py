while True:
    try:
        n = int(input())
    except EOFError:
        break
    result = round(n * 1.6, 1)
    print(result)