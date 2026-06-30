while True:
    try:
        nums = list(map(int, input().split()))
    except EOFError:
        break
    print(f"Size: {len(nums)}")
    print(f"Average: {sum(nums)/len(nums):.3f}")