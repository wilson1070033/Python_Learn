dice = []
for _ in range(4):
    dice.append(int(input()))

cnt = {}
for x in dice:
    if x not in cnt:
        cnt[x] = 1
    else:
        cnt[x] += 1
values = list(cnt.values())

if 4 in values:
    print("WIN")
elif 3 in values or len(cnt) == 4:
    print("R")
else:
    if len(cnt) == 2:
        ans = max(cnt.keys()) * 2
        print(ans)
    else:
        ans = 0
        for x in dice:
            if cnt[x] == 1:
                ans += x
        print(ans)