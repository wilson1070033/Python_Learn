n = int(input())
times = input().split()
duration = []
for i in range(n):
    start = int(times[i * 2])
    end = int(times[i * 2 + 1])
    duration.append((start, 1))
    duration.append((end, -1))
duration.sort(key = lambda x : (x[0], x[1]))
max_car = 0
current_car = 0
for car, type in duration:
    current_car = current_car + type
    max_car = max(max_car, current_car)

print(max_car)