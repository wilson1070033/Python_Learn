start = input().split(" ")
end = input().split(" ")
start = int(start[0]) * 60 + int(start[1])
end = int(end[0]) * 60 + int(end[1])
duration = (end - start) // 30
result = 0
if(duration <= 4):
    result += duration * 30
if(duration > 4 and duration <= 8):
    result += (duration - 4) * 40 + 4 * 30
if(duration > 8):
    result += (duration - 8) * 60 + 4 * 40 + 4 * 30
print(result)
