while True:
    try:
        mon = int(input())
    except EOFError:
        break
    if mon >= 3 and mon <= 5:
        print("Spring")
    elif mon >= 6 and mon <= 8:
        print("Summer")
    elif mon >= 9 and mon <= 11:
        print("Autumn")
    else:
        print("Winter")