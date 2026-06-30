while True:
    try:
        nums = list(map(int, input().split()))
    except EOFError:
        break
    n = len(nums)
    found = False
    for x in nums:
        if nums.count(x) > n / 2:
            print(x)
            found = True
            break
    if not found:
        print("NO")