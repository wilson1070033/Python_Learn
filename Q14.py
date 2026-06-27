while True:
    try:
        n = input()
    except EOFError:
        break
    if(n == n[::-1]):
        print("YES")
    else:
        print("NO")