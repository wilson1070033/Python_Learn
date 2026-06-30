while True:
    try:
        year = int(input())
    except EOFError:
        break
    if year % 400 == 0:
        print("Bissextile Year")
    elif year % 100 == 0:
        print("Common Year")
    elif year % 4 == 0:
        print("Bissextile Year")
    else:
        print("Common Year")