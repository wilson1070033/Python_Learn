while True:
    try:
        r, c = map(int, input().split())
    except EOFError:
        break
    mat = [input().split() for _ in range(r)]
    for j in range(c):
        print(' '.join(mat[i][j] for i in range(r)))