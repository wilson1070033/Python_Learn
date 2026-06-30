n = int(input())

def cal(kwh, rates):
    total = 0

    if kwh <= 120:
        total += kwh * rates[0]

    elif kwh <= 330:
        total += 120 * rates[0]
        total += (kwh - 120) * rates[1]

    elif kwh <= 500:
        total += 120 * rates[0]
        total += 210 * rates[1]
        total += (kwh - 330) * rates[2]

    elif kwh <= 700:
        total += 120 * rates[0]
        total += 210 * rates[1]
        total += 170 * rates[2]
        total += (kwh - 500) * rates[3]

    else:
        total += 120 * rates[0]
        total += 210 * rates[1]
        total += 170 * rates[2]
        total += 200 * rates[3]
        total += (kwh - 700) * rates[4]

    return total


summer_rates = [2.10, 3.02, 4.39, 4.97, 5.63]
non_summer_rates = [2.10, 2.68, 3.61, 4.01, 4.50]

summer = cal(n, summer_rates)
non_summer = cal(n, non_summer_rates)

print(f"Summer months:{summer:.2f}")
print(f"Non-Summer months:{non_summer:.2f}")