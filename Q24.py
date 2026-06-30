r_str = input().strip()
n = int(input())
p = int(input())

if '.' in r_str:
    decimal_places = len(r_str.split('.')[1])
else:
    decimal_places = 0

denom_r = 10 ** decimal_places
num_r = int(r_str.replace('.', ''))

numerator = 0
denominator = 1

for _ in range(n):
    numerator = (numerator + p * denominator) * (denom_r + num_r)
    denominator *= denom_r

print(numerator // denominator)