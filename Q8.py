def is_Prime(n):
    if n < 2:
        print("NO")
    else:
        is_prime = True
        i = 2
        while i * i <= n:
            if n % i == 0:
                is_prime = False
                break
            i += 1
        print("YES" if is_prime else "NO")

while True:
    try:
        n = int(input())
    except EOFError:
        break
    is_Prime(n)