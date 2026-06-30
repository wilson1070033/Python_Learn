n = int(input())
for i in range(n):
    scores = list(map(int, input().split()))

    total = sum(scores)
    fail_count = 0

    for score in scores:
        if score < 60:
            fail_count += 1

    if fail_count == 0:
        print("P")

    elif fail_count == 1:
        if total >= 220:
            print("P")
        else:
            print("M")

    elif fail_count == 2:
        if max(scores) >= 80:
            print("M")
        else:
            print("F")
    else:
        print("F")