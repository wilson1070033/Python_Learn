special = input()
first_prizes = []
for i in range(3):
    first_prizes.append(input())
n = int(input())
count = [0] * 7
money = [2000000, 200000, 40000, 10000, 4000, 1000, 200]
total = 0
for i in range(n):
    ticket = input()
    prize = -1
    if ticket == special:
        prize = 0
    else:
        if ticket in first_prizes:
            prize = 1
        elif any(ticket[-7:] == first[-7:] for first in first_prizes):
            prize = 2
        elif any(ticket[-6:] == first[-6:] for first in first_prizes):
            prize = 3
        elif any(ticket[-5:] == first[-5:] for first in first_prizes):
            prize = 4
        elif any(ticket[-4:] == first[-4:] for first in first_prizes):
            prize = 5
        elif any(ticket[-3:] == first[-3:] for first in first_prizes):
            prize = 6
    if prize != -1:
        count[prize] += 1
        total += money[prize]

print(*count)
print(total)