while True:
    try:
        h, g = map(int, input().split())
    except EOFError:
        break
    if(g == 1):
        result = (h - 80) * 0.7
    else:
        result = (h - 70) * 0.6
    print(f"{result:.1f}")