while True:
    try:
        nums1 = list(map(int, input().split()))
        nums2 = list(map(int, input().split()))
        nums3 = list(map(int, input().split()))
    except EOFError:
        break
    board = [nums1, nums2, nums3]
    lines = []
    for r in range(3):
        lines.append([(r, 0), (r, 1), (r, 2)])
    for c in range(3):
        lines.append([(0, c), (1, c), (2, c)])
    lines.append([(0, 0), (1, 1), (2, 2)])
    lines.append([(0, 2), (1, 1), (2, 0)])
    win = False
    for line in lines:
        values = [board[r][c] for r, c in line]
        if values[0] == values[1] == values[2]:
            win = True
            break
    print(win)