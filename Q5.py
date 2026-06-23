while True:
    try:
        x = int(input())
    except EOFError:
        break
    if x < 0: result = format(x & 0xFF, '08b')
    else: result = format(x, '08b')
    print(result)