while True:
    try:
        a = input().split(" ")
        x = int(a[0])
        y = int(a[1])
    except EOFError:
        break
    if (x ** 2 + y ** 2) ** 0.5 > 200 : print("outside")
    else : print("inside")