def digit_sum(x):
    return sum(int(ch) for ch in str(abs(x)))

while True:
    try:
        n = int(input())
        nums = list(map(int, input().split()))
        nums.sort(key = lambda x: (digit_sum(x), x))
        print(*nums)
    except EOFError:
        break