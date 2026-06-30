n = int(input())
for _ in range(n):
    T, m, k = map(int, input().split())
    prices = list(map(int, input().split()))
    prices.sort()
    total = sum(prices[:m])
    if total <= T:
        print(total)
    else:
        print("Impossible")