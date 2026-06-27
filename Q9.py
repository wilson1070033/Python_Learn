def solution(n):
    total = 0
    for i in range(1,n+1):
        if i % 3 == 0:
            total += i
    return total

while True:
    try:
        a = int(input())
    except EOFError:
        break
    print(solution(a))