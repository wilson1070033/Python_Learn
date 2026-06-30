while True:
    try:
        n = list(map(float, input().split()))
    except EOFError:
        break
    print(f"maximum:{max(n):.2f}")
    print(f"minimum:{min(n):.2f}")
