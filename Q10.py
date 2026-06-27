def gcd(a,b):
    if b == 0:
        return a
    return gcd(b,a%b)

while True:
    try:
        a, b = map(int, input().split())
    except EOFError:
        break
    print(gcd(a,b))