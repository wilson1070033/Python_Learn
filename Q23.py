N, a1, a2, a3 = map(int, input().split(','))
cost = a1 * 15 + a2 * 20 + a3 * 30
change = N - cost
if change < 0:
    print(0)
else:
    fifty = change // 50
    change %= 50
    five = change // 5
    change %= 5
    one = change
    print(f"{one},{five},{fifty}")
